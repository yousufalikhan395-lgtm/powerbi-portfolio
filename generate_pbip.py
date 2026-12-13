"""
Generate real Power BI Project (PBIP) folders for both portfolio projects:
semantic model (TMDL: tables, measures, relationships, CSV partitions)
+ report (PBIR: 3 pages of visuals). Open the .pbip file in Power BI
Desktop and the full dashboard loads; Save As .pbix from Desktop to get
the binary file. Data paths live in ONE parameter (expressions.tmdl
DataFolder) so the folder stays portable-ish: edit that one line if the
project folder moves.
Run: python generate_pbip.py
"""
import csv, itertools, json, os, re, shutil, uuid

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE_THEME = os.path.join(ROOT, "assets", "CY24SU10.json")
VC_SCHEMA = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.7.0/schema.json"
DARK_MODE = False  # set per-project in __main__ (Banking = dark executive theme, E-commerce = light)

def solid(color):
    return {"solid": {"color": {"expr": {"Literal": {"Value": f"'{color}'"}}}}}

def lit(value):
    return {"expr": {"Literal": {"Value": value}}}

def guid(): return str(uuid.uuid4())
def hexname(n=20): return uuid.uuid4().hex[:n]

# ---------------- DAX parsing ----------------
def parse_dax(path):
    measures, cur, buf, fmt = [], None, [], None
    def flush():
        if cur:
            measures.append((cur, " ".join(" ".join(buf).split()), fmt))
    for line in open(path, encoding="utf-8"):
        s = line.rstrip("\n")
        m = re.match(r"^([A-Za-z][^=/]*?)\s*=\s*$", s)
        if m and not s.startswith("//"):
            if m.group(1).strip().startswith("VAR ") and cur:
                buf.append(s.strip()); continue
            flush(); cur = m.group(1).strip(); buf = []; fmt = None; continue
        if cur is None: continue
        if s.strip().startswith("//"):
            if "Format:" in s: fmt = s.split("Format:", 1)[1].strip()
            continue
        if s.strip(): buf.append(s.strip())
    flush()
    def fmtstr(f):
        if not f: return None
        if "Currency" in f: return "$#,##0"
        if "Percentage, 1" in f: return "0.0%"
        if "Percentage, 2" in f: return "0.00%"
        if "Percentage" in f: return "0%"
        if "Whole" in f: return "#,##0"
        return None
    return [(n, e, fmtstr(f)) for n, e, f in measures if e]

# ---------------- column inference ----------------
DATE_COLS = {("dim_customer","CustomerSince"), ("fact_sales","OrderDate"), ("dim_date","Date"),
             ("dim_borrower","CustomerSince"), ("fact_loans","IssueDate")}
BOOL_COLS = {("dim_date","IsWeekend")}

def infer_columns(csv_path, table):
    with open(csv_path, encoding="utf-8") as fh:
        reader = csv.reader(fh); header = next(reader)
        rows = list(itertools.islice(reader, 300))
    cols = []
    for i, name in enumerate(header):
        vals = [r[i] for r in rows if i < len(r) and r[i] != ""]
        sample = vals[0] if vals else ""
        if (table, name) in DATE_COLS: dt, mt = "dateTime", "type date"
        elif (table, name) in BOOL_COLS: dt, mt = "boolean", "type text"
        elif re.fullmatch(r"-?\d+", sample or ""): dt, mt = "int64", "Int64.Type"
        elif re.fullmatch(r"-?\d*\.\d+", sample or ""): dt, mt = "double", "type number"
        else: dt, mt = "string", "type text"
        hidden = name.endswith("ID") or name in ("OrderID", "LoanID")
        summ = "sum" if dt in ("int64", "double") and not hidden else "none"
        cols.append(dict(name=name, dataType=dt, mType=mt, hidden=hidden, summarizeBy=summ))
    return header, cols

def q(name):  # TMDL-quote if needed
    return f"'{name}'" if re.search(r"[^A-Za-z0-9_]", name) else name

# ---------------- TMDL writers ----------------
def tmdl_table(table, cols, measures, csv_name, ncols, bool_cols, is_date=False):
    L = [f"table {q(table)}", f"\tlineageTag: {guid()}"]
    if is_date: L.append("\tdataCategory: Time")
    L.append("")
    for mname, expr, fmt in measures:
        L.append(f"\tmeasure {q(mname)} = {expr}")
        if fmt: L.append(f"\t\tformatString: {fmt}")
        L.append(f"\t\tlineageTag: {guid()}"); L.append("")
    for c in cols:
        L.append(f"\tcolumn {q(c['name'])}")
        if is_date and c["name"] == "Date": L.append("\t\tisKey")
        L.append(f"\t\tdataType: {c['dataType']}")
        if c["hidden"]: L.append("\t\tisHidden")
        L.append(f"\t\tlineageTag: {guid()}")
        L.append(f"\t\tsummarizeBy: {c['summarizeBy']}")
        L.append(f"\t\tsourceColumn: {c['name']}"); L.append("")
    types = ", ".join('{"%s", %s}' % (c["name"], c["mType"]) for c in cols)
    steps = [f'\t\t\tSource = Csv.Document(File.Contents(#"DataFolder" & "{csv_name}"), [Delimiter=",", Columns={ncols}, Encoding=65001, QuoteStyle=QuoteStyle.None]),',
             '\t\t\t#"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),',
             f'\t\t\t#"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers", {{{types}}})']
    last = '#"Changed Type"'
    for bc in bool_cols:
        nxt = '#' + '"' + bc + ' Fixed"'
        steps[-1] += ","
        steps.append('\t\t\t' + nxt + ' = Table.TransformColumns(' + last + ', {{"' + bc + '", each Text.Lower(Text.From(_)) = "true", type logical}})')
        last = nxt
    L.append(f"\tpartition {q(table)} = m")
    L.append("\t\tmode: import")
    L.append("\t\tsource = ```")
    L.append("\t\t\tlet")
    L.extend(steps)
    L.append("\t\tin"); L.append(f"\t\t\t{last}")
    L.append("\t\t```"); L.append("")
    L.append("\t\tannotation PBI_NavigationStepName = Navigation"); L.append("")
    L.append("\t\tannotation PBI_ResultType = Table"); L.append("")
    return "\n".join(L)

def write_semantic_model(model_dir, model_name, tables, relationships, fact_table, measures, data_dir_abs):
    definition = os.path.join(model_dir, "definition")
    os.makedirs(os.path.join(definition, "tables"), exist_ok=True)
    with open(os.path.join(model_dir, ".platform"), "w", encoding="utf-8") as f:
        json.dump({"$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
                   "metadata": {"type": "SemanticModel", "displayName": model_name},
                   "config": {"version": "2.0", "logicalId": guid()}}, f, indent=2)
    with open(os.path.join(model_dir, "definition.pbism"), "w", encoding="utf-8") as f:
        json.dump({"$schema": "https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json",
                   "version": "4.2", "settings": {"qnaEnabled": True}}, f, indent=2)
    with open(os.path.join(definition, "database.tmdl"), "w", encoding="utf-8", newline="\r\n") as f:
        f.write("database\n\tcompatibilityLevel: 1702\n")
    refs = "\n".join(f"ref table {q(t)}" for t in tables)
    model_tmdl = ("model %s\n\tculture: en-US\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n"
                  "\tdiscourageImplicitMeasures\n\tsourceQueryCulture: en-US\n\tdataAccessOptions\n"
                  "\t\tlegacyRedirects\n\t\treturnErrorValuesAsNull\n\nqueryGroup Parameters\n"
                  "\tannotation PBI_QueryGroupOrder = 0\n\n%s\n" % (model_name.replace(" ", "_"), refs))
    with open(os.path.join(definition, "model.tmdl"), "w", encoding="utf-8", newline="\r\n") as f:
        f.write(model_tmdl)
    df_path = data_dir_abs.replace("\\", "/") + "/"  # forward slashes: a trailing backslash would escape the closing quote in M
    expr = ('expression DataFolder = "%s" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]\n'
            "\tlineageTag: %s\n\tqueryGroup: Parameters\n\n\tannotation PBI_NavigationStepName = Navigation\n\n"
            "\tannotation PBI_ResultType = Text\n" % (df_path, guid()))
    with open(os.path.join(definition, "expressions.tmdl"), "w", encoding="utf-8", newline="\r\n") as f:
        f.write(expr)
    rel_lines = []
    for (ft, fc, tt, tc) in relationships:
        rel_lines.append(f"relationship {guid()}\n\tfromColumn: {q(ft)}.{q(fc)}\n\ttoColumn: {q(tt)}.{q(tc)}\n")
    with open(os.path.join(definition, "relationships.tmdl"), "w", encoding="utf-8", newline="\r\n") as f:
        f.write("\n".join(rel_lines))
    for t in tables:
        csv_path = os.path.join(data_dir_abs, f"{t}.csv")
        header, cols = infer_columns(csv_path, t)
        bool_cols = [c["name"] for c in cols if (t, c["name"]) in BOOL_COLS]
        content = tmdl_table(t, cols, measures if t == fact_table else [], f"{t}.csv", len(header), bool_cols,
                             is_date=(t == "dim_date"))
        with open(os.path.join(definition, "tables", f"{t}.tmdl"), "w", encoding="utf-8", newline="\r\n") as f:
            f.write(content)

# ---------------- PBIR writers ----------------
def field(kind, entity, prop):
    key = "Column" if kind == "C" else "Measure"
    return {key: {"Expression": {"SourceRef": {"Entity": entity}}, "Property": prop}}

def proj(kind, entity, prop, active=False):
    p = {"field": field(kind, entity, prop), "queryRef": f"{entity}.{prop}", "nativeQueryRef": prop}
    if active: p["active"] = True
    return p

def visual(vtype, x, y, w, h, roles, sorts=None, objects=None, vco=None):
    if vtype == "tableEx":
        # Desktop 2.160 table (PivotTableVisuals) crashes with
        # "Cannot read properties of undefined (reading 'isMeasure')"
        # when table projections carry active:false / sortDefinition.
        # Reference pattern: every column active, no sortDefinition.
        sorts = None
    qs = {}
    for role, items in roles.items():
        qs[role] = {"projections": [proj(k, e, p, active=(True if vtype == "tableEx" else (i == 0 and role in ("Category", "Values", "Axis")))) for i, (k, e, p) in enumerate(items)]}
    v = {"visualType": vtype, "query": {"queryState": qs}, "drillFilterOtherVisuals": True}
    if sorts:
        v["query"]["sortDefinition"] = {"sort": [{"field": field(k, e, p), "direction": d} for k, e, p, d in sorts]}
    if objects is not None: v["objects"] = objects
    if vco is not None: v["visualContainerObjects"] = vco
    if DARK_MODE and vtype != "textbox":
        if vtype == "tableEx":
            # light card on the dark page: guaranteed readable table text
            v["visualContainerObjects"] = {
                "background": [{"properties": {"show": lit("true"), "color": solid("#F4F6FA"), "transparency": lit("0D")}}],
                "title": [{"properties": {"show": lit("true"), "fontColor": solid("#1F3864")}}],
            }
        else:
            v["visualContainerObjects"] = {
                "background": [{"properties": {"show": lit("true"), "color": solid("#1A2742"), "transparency": lit("0D")}}],
                "title": [{"properties": {"show": lit("true"), "fontColor": solid("#E8EEF7")}}],
                "border": [{"properties": {"show": lit("false")}}],
            }
            objs = {}
            if vtype in ("barChart", "columnChart", "lineChart"):
                objs["categoryAxis"] = [{"properties": {"labelColor": solid("#C7D2E4")}}]
                objs["valueAxis"] = [{"properties": {"labelColor": solid("#C7D2E4"), "gridlineColor": solid("#2A3A5C")}}]
            if vtype == "donutChart":
                objs["legend"] = [{"properties": {"show": lit("true")}}]
            if vtype == "card":
                objs["labels"] = [{"properties": {"color": solid("#F2C14E")}}]
                objs["categoryLabels"] = [{"properties": {"color": solid("#A9B4C7")}}]
            if objs:
                v["objects"] = {**v.get("objects", {}), **objs}
    return {"$schema": VC_SCHEMA, "name": hexname(), "position": {"x": x, "y": y, "z": 0, "height": h, "width": w, "tabOrder": 0}, "visual": v}

def title_box(title, subtitle):
    vco = {k: [{"properties": {"show": {"expr": {"Literal": {"Value": "false"}}}}}] for k in ("title", "background", "border")}
    title_color = "#F2C14E" if DARK_MODE else "#1F3864"
    sub_color = "#A9B4C7" if DARK_MODE else "#605E5C"
    objs = {"general": [{"properties": {"paragraphs": [
        {"textRuns": [{"value": title, "textStyle": {"fontFamily": "'Segoe UI Semibold', wf_segoe-ui_semibold, helvetica, arial, sans-serif", "fontSize": "24pt", "color": title_color}}]},
        {"textRuns": [{"value": subtitle, "textStyle": {"fontFamily": "'Segoe UI', wf_segoe-ui_normal, helvetica, arial, sans-serif", "fontSize": "11pt", "color": sub_color}}]},
    ]}}]}
    return visual("textbox", 16, 10, 820, 64, {}, objects=objs, vco=vco)

def card(measure, fact, x):
    return visual("card", x, 84, 300, 118, {"Values": [("M", fact, measure)]},
                  sorts=[("M", fact, measure, "Descending")])

def write_report(report_dir, display_name, pages, dark=False, data_colors=None):
    os.makedirs(os.path.join(report_dir, "definition", "pages"), exist_ok=True)
    os.makedirs(os.path.join(report_dir, "StaticResources", "RegisteredResources"), exist_ok=True)
    os.makedirs(os.path.join(report_dir, "StaticResources", "SharedResources", "BaseThemes"), exist_ok=True)
    with open(os.path.join(report_dir, "definition.pbir"), "w", encoding="utf-8") as f:
        json.dump({"$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
                   "version": "4.0", "datasetReference": {"byPath": {"path": "../MODEL_DIR"}}}, f, indent=2)
    with open(os.path.join(report_dir, ".platform"), "w", encoding="utf-8") as f:
        json.dump({"$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
                   "metadata": {"type": "Report", "displayName": display_name},
                   "config": {"version": "2.0", "logicalId": guid()}}, f, indent=2)
    with open(os.path.join(report_dir, "definition", "version.json"), "w", encoding="utf-8") as f:
        json.dump({"$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/versionMetadata/1.0.0/schema.json",
                   "version": "2.0.0"}, f, indent=2)
    report_json = {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/report/3.0.0/schema.json",
        "themeCollection": {
            "baseTheme": {"name": "CY24SU10", "reportVersionAtImport": {"visual": "1.8.97", "report": "2.0.97", "page": "1.3.97"}, "type": "SharedResources"},
            "customTheme": {"name": "theme.json", "reportVersionAtImport": {"visual": "1.8.100", "report": "2.0.100", "page": "1.3.100"}, "type": "RegisteredResources"}},
        "resourcePackages": [
            {"name": "SharedResources", "type": "SharedResources", "items": [{"name": "CY24SU10", "path": "BaseThemes/CY24SU10.json", "type": "BaseTheme"}]},
            {"name": "RegisteredResources", "type": "RegisteredResources", "items": [{"name": "theme.json", "path": "theme.json", "type": "CustomTheme"}]}],
        "settings": {"useStylableVisualContainerHeader": True, "defaultFilterActionIsDataFilter": True,
                     "defaultDrillFilterOtherVisuals": True, "allowChangeFilterTypes": True,
                     "allowInlineExploration": True, "useEnhancedTooltips": True}}
    with open(os.path.join(report_dir, "definition", "report.json"), "w", encoding="utf-8") as f:
        json.dump(report_json, f, indent=2)
    if dark:
        theme = {"name": "theme.json", "dataColors": data_colors or ["#5DA9E9", "#F2C14E", "#3BB273", "#E4572E", "#9B7EDE", "#7FB3D5"],
                 "tableAccent": "#5DA9E9", "maximum": "#3BB273", "center": "#F2C14E", "minimum": "#E4572E"}
    else:
        theme = {"name": "theme.json", "dataColors": ["#1F3864", "#0E7C7B", "#E67E22", "#6C3483", "#7F8C8D", "#C0392B"],
                 "tableAccent": "#1F3864", "maximum": "#0E7C7B", "center": "#E67E22", "minimum": "#F1F1F1"}
    with open(os.path.join(report_dir, "StaticResources", "RegisteredResources", "theme.json"), "w", encoding="utf-8") as f:
        json.dump(theme, f, indent=2)
    shutil.copyfile(BASE_THEME, os.path.join(report_dir, "StaticResources", "SharedResources", "BaseThemes", "CY24SU10.json"))
    page_ids = []
    for folder, disp, visuals in pages:
        pid = hexname()
        page_ids.append(pid)
        pdir = os.path.join(report_dir, "definition", "pages", pid)  # folder must be named by page id (validator + scaffold convention)
        os.makedirs(os.path.join(pdir, "visuals"), exist_ok=True)
        page = {"$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/page/1.4.0/schema.json",
                "name": pid, "displayName": disp, "displayOption": "FitToPage", "height": 720, "width": 1280}
        if dark:
            page["objects"] = {"background": [{"properties": {"color": solid("#0E1626"), "transparency": lit("0D")}}]}
        with open(os.path.join(pdir, "page.json"), "w", encoding="utf-8") as f:
            json.dump(page, f, indent=2)
        for i, vis in enumerate(visuals):
            vdir = os.path.join(pdir, "visuals", f"visual{i+1}")
            os.makedirs(vdir, exist_ok=True)
            vis["position"]["z"] = 1000 + i * 100; vis["position"]["tabOrder"] = i * 1000
            with open(os.path.join(vdir, "visual.json"), "w", encoding="utf-8") as f:
                json.dump(vis, f, indent=2)
    with open(os.path.join(report_dir, "definition", "pages", "pages.json"), "w", encoding="utf-8") as f:
        json.dump({"$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/pagesMetadata/1.0.0/schema.json",
                   "pageOrder": page_ids, "activePageName": page_ids[0]}, f, indent=2)

def build_project(folder, model_name, display_name, tables, relationships, fact, measures, pages, data_dir, dark=False, data_colors=None):
    report_dirname = f"{model_name}.Report"; model_dirname = f"{model_name}.SemanticModel"
    report_dir = os.path.join(folder, report_dirname); model_dir = os.path.join(folder, model_dirname)
    for d in (report_dir, model_dir):
        if os.path.exists(d): shutil.rmtree(d)
    write_semantic_model(model_dir, model_name, tables, relationships, fact, measures, data_dir)
    write_report(report_dir, display_name, pages, dark=dark, data_colors=data_colors)
    # fix datasetReference to the real model folder name
    pbir = os.path.join(report_dir, "definition.pbir")
    txt = open(pbir, encoding="utf-8").read().replace("../MODEL_DIR", f"../{model_dirname}")
    open(pbir, "w", encoding="utf-8").write(txt)
    pbip = {"$schema": "https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json",
            "version": "1.0", "artifacts": [{"report": {"path": report_dirname}}], "settings": {"enableAutoRecovery": True}}
    with open(os.path.join(folder, f"{model_name}.pbip"), "w", encoding="utf-8") as f:
        json.dump(pbip, f, indent=2)
    with open(os.path.join(folder, ".gitignore"), "w", encoding="utf-8") as f:
        f.write("**/.pbi/localSettings.json\n**/.pbi/cache.abf\n")
    print("built", os.path.join(folder, f"{model_name}.pbip"))

# ---------------- Project 1 pages ----------------
def p1_pages():
    F = "fact_sales"; DC = "dim_customer"; DP = "dim_product"; DD = "dim_date"
    cards = [card(m, F, x) for m, x in zip(["Total Sales", "Total Profit", "Total Orders", "Return Rate %"], [16, 332, 648, 964])]
    pg1 = [title_box("Global E-commerce - Executive Overview", "Sales, profit and orders | Jan 2023 - Dec 2025")] + cards + [
        visual("lineChart", 16, 222, 630, 470, {"Category": [("C", DD, "YearMonth")], "Y": [("M", F, "Total Sales")]}),
        visual("barChart", 662, 222, 602, 228, {"Category": [("C", DP, "Category")], "Y": [("M", F, "Total Sales")]},
               sorts=[("M", F, "Total Sales", "Descending")]),
        visual("barChart", 662, 466, 602, 226, {"Category": [("C", F, "Region")], "Y": [("M", F, "Total Sales")]},
               sorts=[("M", F, "Total Sales", "Descending")]),
    ]
    pg2 = [title_box("Customer Analytics", "Who buys, how often, and what they are worth"),
        visual("columnChart", 16, 84, 410, 300, {"Category": [("C", DC, "Segment")], "Y": [("M", F, "Total Sales")]},
               sorts=[("M", F, "Total Sales", "Descending")]),
        visual("donutChart", 442, 84, 410, 300, {"Category": [("C", DC, "Country")], "Y": [("M", F, "Total Sales")]}),
        visual("columnChart", 868, 84, 396, 300, {"Category": [("C", DC, "AcquisitionChannel")], "Y": [("M", F, "Total Sales")]},
               sorts=[("M", F, "Total Sales", "Descending")]),
        visual("tableEx", 16, 404, 1248, 300, {"Values": [("C", DC, "CustomerName"), ("C", DC, "Segment"), ("M", F, "Customer LTV"), ("M", F, "Customer Orders")]},
               sorts=[("M", F, "Customer LTV", "Descending")]),
    ]
    pg3 = [title_box("Product and Profitability", "Margin, channel profit and best sellers"),
        visual("barChart", 16, 84, 620, 300, {"Category": [("C", DP, "Category")], "Y": [("M", F, "Profit Margin %")]},
               sorts=[("M", F, "Profit Margin %", "Descending")]),
        visual("columnChart", 652, 84, 612, 300, {"Category": [("C", F, "Channel")], "Y": [("M", F, "Total Profit")]},
               sorts=[("M", F, "Total Profit", "Descending")]),
        visual("tableEx", 16, 404, 1248, 300, {"Values": [("C", DP, "ProductName"), ("C", DP, "Category"), ("M", F, "Total Sales"), ("M", F, "Profit Margin %")]},
               sorts=[("M", F, "Total Sales", "Descending")]),
    ]
    return [("page1", "Executive Overview", pg1), ("page2", "Customer Analytics", pg2), ("page3", "Product and Profitability", pg3)]

def p2_pages():
    F = "fact_loans"; DB = "dim_borrower"; BR = "dim_branch"; DD = "dim_date"
    cards = [card(m, F, x) for m, x in zip(["Total Disbursed", "Loans Issued", "Avg Interest Rate %", "Default Rate %"], [16, 332, 648, 964])]
    pg1 = [title_box("Banking Loan Portfolio - Overview", "Disbursement, yield and portfolio health | Jan 2022 - Dec 2025")] + cards + [
        visual("lineChart", 16, 222, 630, 470, {"Category": [("C", DD, "YearMonth")], "Y": [("M", F, "Total Disbursed")]}),
        visual("barChart", 662, 222, 602, 228, {"Category": [("C", F, "LoanType")], "Y": [("M", F, "Total Disbursed")]},
               sorts=[("M", F, "Total Disbursed", "Descending")]),
        visual("donutChart", 662, 466, 602, 226, {"Category": [("C", F, "LoanStatus")], "Y": [("M", F, "Loans Issued")]}),
    ]
    pg2 = [title_box("Risk and Defaults", "Where credit risk concentrates"),
        visual("columnChart", 16, 84, 410, 300, {"Category": [("C", DB, "CreditBand")], "Y": [("M", F, "Default Rate %")]},
               sorts=[("M", F, "Default Rate %", "Descending")]),
        visual("barChart", 442, 84, 410, 300, {"Category": [("C", F, "LoanType")], "Y": [("M", F, "Default Rate %")]},
               sorts=[("M", F, "Default Rate %", "Descending")]),
        visual("columnChart", 868, 84, 396, 300, {"Category": [("C", DD, "Year")], "Y": [("M", F, "Default Rate %")]}),
        visual("tableEx", 16, 404, 1248, 300, {"Values": [("C", F, "LoanType"), ("M", F, "Loans Issued"), ("M", F, "Total Disbursed"), ("M", F, "Default Rate %")]},
               sorts=[("M", F, "Total Disbursed", "Descending")]),
    ]
    pg3 = [title_box("Branch and Customer Performance", "Distribution network and borrower mix"),
        visual("barChart", 16, 84, 620, 300, {"Category": [("C", BR, "Region")], "Y": [("M", F, "Total Disbursed")]},
               sorts=[("M", F, "Total Disbursed", "Descending")]),
        visual("columnChart", 652, 84, 612, 300, {"Category": [("C", DB, "Occupation")], "Y": [("M", F, "Loans Issued")]},
               sorts=[("M", F, "Loans Issued", "Descending")]),
        visual("tableEx", 16, 404, 1248, 300, {"Values": [("C", BR, "BranchName"), ("C", BR, "Region"), ("M", F, "Total Disbursed"), ("M", F, "Loans Issued"), ("M", F, "Default Rate %")]},
               sorts=[("M", F, "Total Disbursed", "Descending")]),
    ]
    return [("page1", "Portfolio Overview", pg1), ("page2", "Risk and Defaults", pg2), ("page3", "Branch and Customer Performance", pg3)]

if __name__ == "__main__":
    import sys
    only = sys.argv[1].lower() if len(sys.argv) > 1 else ""  # "banking" | "ecommerce" | "" (both)
    p1dir = os.path.join(ROOT, "01-ecommerce-sales"); p2dir = os.path.join(ROOT, "02-banking-loans")
    if only != "banking":
        m1 = parse_dax(os.path.join(p1dir, "dax_measures.dax"))
        print("P1 measures:", len(m1), [m[0] for m in m1])
        build_project(p1dir, "EcommerceSales", "Ecommerce Sales Dashboard",
                      ["dim_date", "dim_customer", "dim_product", "fact_sales"],
                      [("fact_sales", "CustomerID", "dim_customer", "CustomerID"),
                       ("fact_sales", "ProductID", "dim_product", "ProductID"),
                       ("fact_sales", "OrderDate", "dim_date", "Date")],
                      "fact_sales", m1, p1_pages(), os.path.join(p1dir, "data"))
    if only != "ecommerce":
        m2 = parse_dax(os.path.join(p2dir, "dax_measures.dax"))
        print("P2 measures:", len(m2), [m[0] for m in m2])
        DARK_MODE = True  # Banking gets the dark executive theme; E-commerce stays light
        build_project(p2dir, "BankingLoans", "Banking Loans Dashboard",
                      ["dim_date", "dim_borrower", "dim_branch", "dim_loan_product", "fact_loans"],
                      [("fact_loans", "CustomerID", "dim_borrower", "CustomerID"),
                       ("fact_loans", "BranchID", "dim_branch", "BranchID"),
                       ("fact_loans", "IssueDate", "dim_date", "Date"),
                       ("fact_loans", "LoanType", "dim_loan_product", "LoanType")],
                      "fact_loans", m2, p2_pages(), os.path.join(p2dir, "data"),
                      dark=True, data_colors=["#5DA9E9", "#F2C14E", "#3BB273", "#E4572E", "#9B7EDE", "#7FB3D5"])
