# -*- coding: utf-8 -*-
"""
Full Generator for MCA 2nd Semester Mini Project Report:
Title: AI MALICIOUS FILE DETECTION SYSTEM
Format: Downloadable .docx with strictly Black font colour throughout.
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_borders(cell, top='single', bottom='single', left='single', right='single', sz=4, color='000000'):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for edge, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        if val:
            element = OxmlElement(f'w:{edge}')
            element.set(qn('w:val'), val)
            element.set(qn('w:sz'), str(sz))
            element.set(qn('w:space'), '0')
            element.set(qn('w:color'), color)
            tcBorders.append(element)
    tcPr.append(tcBorders)

def add_header(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.keep_with_next = True
    h.paragraph_format.space_before = Pt(14)
    h.paragraph_format.space_after = Pt(6)
    for r in h.runs:
        r.font.name = 'Times New Roman'
        r.font.color.rgb = RGBColor(0, 0, 0)
        r.bold = True
        if level == 1:
            r.font.size = Pt(15)
        elif level == 2:
            r.font.size = Pt(13)
        else:
            r.font.size = Pt(11.5)
    return h

def add_para(doc, text="", bold_prefix="", italic=False, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    p.alignment = align
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = 'Times New Roman'
        rb.font.size = Pt(11)
        rb.font.color.rgb = RGBColor(0, 0, 0)
        rb.bold = True
    if text:
        rt = p.add_run(text)
        rt.font.name = 'Times New Roman'
        rt.font.size = Pt(11)
        rt.font.color.rgb = RGBColor(0, 0, 0)
        rt.italic = italic
    return p

def add_bullet(doc, text="", bold_prefix=""):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.left_indent = Inches(0.4)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = 'Times New Roman'
        rb.font.size = Pt(11)
        rb.font.color.rgb = RGBColor(0, 0, 0)
        rb.bold = True
    if text:
        rt = p.add_run(text)
        rt.font.name = 'Times New Roman'
        rt.font.size = Pt(11)
        rt.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_table_custom(doc, headers, data, col_widths=None):
    tbl = doc.add_table(rows=len(data) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Format Header Row
    hdr_row = tbl.rows[0]
    for idx, heading in enumerate(headers):
        cell = hdr_row.cells[idx]
        set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
        set_cell_borders(cell, top='single', bottom='single', left='single', right='single', sz=6, color='000000')
        shd = parse_xml(r'<w:shd {} w:fill="EAEAEA"/>'.format(nsdecls('w')))
        cell._tc.get_or_add_tcPr().append(shd)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(heading)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0, 0, 0)
        if col_widths and idx < len(col_widths):
            cell.width = Inches(col_widths[idx])
            
    # Format Data Rows
    for r_idx, row_values in enumerate(data):
        row = tbl.rows[r_idx + 1]
        for c_idx, val in enumerate(row_values):
            cell = row.cells[c_idx]
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            set_cell_borders(cell, top='single', bottom='single', left='single', right='single', sz=4, color='000000')
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(str(val))
            r.font.name = 'Times New Roman'
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(0, 0, 0)
            if col_widths and c_idx < len(col_widths):
                cell.width = Inches(col_widths[c_idx])
                
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(6)

def add_code_block(doc, code_text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_margins(cell, top=100, bottom=100, left=150, right=150)
    set_cell_borders(cell, top='single', bottom='single', left='single', right='single', sz=6, color='000000')
    shd = parse_xml(r'<w:shd {} w:fill="F8F8F8"/>'.format(nsdecls('w')))
    cell._tc.get_or_add_tcPr().append(shd)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(code_text)
    r.font.name = 'Consolas'
    r.font.size = Pt(9.0)
    r.font.color.rgb = RGBColor(0, 0, 0)
    
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(6)

def add_screenshot_placeholder(doc, figure_title, description):
    tbl = doc.add_table(rows=2, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_box = tbl.cell(0, 0)
    cell_box.width = Inches(6.5)
    set_cell_margins(cell_box, top=260, bottom=260, left=150, right=150)
    set_cell_borders(cell_box, top='dashed', bottom='dashed', left='dashed', right='dashed', sz=6, color='000000')
    shd = parse_xml(r'<w:shd {} w:fill="FAFAFA"/>'.format(nsdecls('w')))
    cell_box._tc.get_or_add_tcPr().append(shd)
    
    p_box = cell_box.paragraphs[0]
    p_box.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p_box.add_run("[ PASTE SCREENSHOT HERE ]\n")
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(0, 0, 0)
    
    r2 = p_box.add_run(f"System View: {description}")
    r2.font.name = 'Times New Roman'
    r2.font.size = Pt(9.5)
    r2.font.italic = True
    r2.font.color.rgb = RGBColor(0, 0, 0)

    cell_caption = tbl.cell(1, 0)
    set_cell_margins(cell_caption, top=50, bottom=50, left=100, right=100)
    p_cap = cell_caption.paragraphs[0]
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_cap = p_cap.add_run(figure_title)
    r_cap.font.name = 'Times New Roman'
    r_cap.font.size = Pt(10)
    r_cap.font.bold = True
    r_cap.font.color.rgb = RGBColor(0, 0, 0)
    
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(6)

def generate_report():
    doc = Document()
    
    # Page Margins: Standard 1 inch (72 pt) all around
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Global Font Enforcement: Times New Roman, Black Color
    for style_name in ['Normal', 'Heading 1', 'Heading 2', 'Heading 3']:
        if style_name in doc.styles:
            st = doc.styles[style_name]
            st.font.name = 'Times New Roman'
            st.font.color.rgb = RGBColor(0, 0, 0)

    # ==========================================
    # 0. TITLE / COVER PAGE
    # ==========================================
    p_space = doc.add_paragraph()
    p_space.paragraph_format.space_before = Pt(36)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(12)
    r_title = p_title.add_run("AI MALICIOUS FILE DETECTION SYSTEM")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(22)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0, 0, 0)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(30)
    r_sub = p_sub.add_run("A Static Binary Analysis & Machine Learning Pipeline with Natural Language Processing for Rapid Threat Identification")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(13)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(0, 0, 0)

    p_desc = doc.add_paragraph()
    p_desc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_desc.paragraph_format.space_after = Pt(60)
    r_desc = p_desc.add_run("A Mini Project Report Submitted in Partial Fulfillment of the Requirements for the Degree of\nMASTER OF COMPUTER APPLICATIONS (MCA)\n(2nd Semester)")
    r_desc.font.name = 'Times New Roman'
    r_desc.font.size = Pt(12)
    r_desc.font.bold = True
    r_desc.font.color.rgb = RGBColor(0, 0, 0)

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.space_after = Pt(80)
    r_meta = p_meta.add_run("Submitted By:\nCandidate Names: Rajdeep & Mukesh\nDegree: Master of Computer Applications (MCA)\nCourse: MCA 2nd Semester Project\nAcademic Session: 2026\n\n© 2026 Rajdeep & Mukesh . All rights reserved.")
    r_meta.font.name = 'Times New Roman'
    r_meta.font.size = Pt(11.5)
    r_meta.font.color.rgb = RGBColor(0, 0, 0)

    p_tech = doc.add_paragraph()
    p_tech.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tech = p_tech.add_run("Core Technology Stack:\nPython | Flask Framework | Scikit-Learn (Random Forest) | NLTK (Natural Language Toolkit)\nPEFile Parser | MySQL Relational Database | Responsive Web Interface")
    r_tech.font.name = 'Times New Roman'
    r_tech.font.size = Pt(10)
    r_tech.font.italic = True
    r_tech.font.color.rgb = RGBColor(0, 0, 0)

    doc.add_page_break()

    # ==========================================
    # TABLE OF CONTENTS
    # ==========================================
    p_toc_head = doc.add_paragraph()
    p_toc_head.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc_head.paragraph_format.space_after = Pt(18)
    r_toc = p_toc_head.add_run("TABLE OF CONTENTS")
    r_toc.font.name = 'Times New Roman'
    r_toc.font.size = Pt(16)
    r_toc.font.bold = True
    r_toc.font.color.rgb = RGBColor(0, 0, 0)

    toc_items = [
        ("1. Introduction", "1"),
        ("   1.1 Context and Background", "1"),
        ("   1.2 Limitations of Traditional Antivirus Solutions", "1"),
        ("   1.3 Static vs. Dynamic Malware Analysis", "2"),
        ("   1.4 Project Objectives", "2"),
        ("2. Project Overview", "3"),
        ("   2.1 Problem Statement", "3"),
        ("   2.2 Proposed Solution", "3"),
        ("   2.3 Scope and Target Audience", "4"),
        ("   2.4 Core Capabilities & Key Deliverables", "4"),
        ("3. System Architecture", "5"),
        ("   3.1 Architectural Philosophy (Three-Tier Model)", "5"),
        ("   3.2 Presentation Tier (Frontend & Security Assistant Chatbot)", "5"),
        ("   3.3 Application Logic & Inference Tier (Flask & Random Forest)", "6"),
        ("   3.4 Data Storage Tier (MySQL Relational Schema)", "6"),
        ("   3.5 High-Level Architectural Dataflow Diagram", "7"),
        ("4. NLP Techniques and NLTK Components Used", "8"),
        ("   4.1 Role of Natural Language Processing in Malware Analysis", "8"),
        ("   4.2 Printable String Mining & Regular Expression Parsing", "8"),
        ("   4.3 NLTK Tokenization via Punkt Tokenizer", "9"),
        ("   4.4 Lexical Diversity / Type-Token Ratio (TTR) Computation", "9"),
        ("   4.5 Detecting Script Obfuscation & Encrypted Payloads", "10"),
        ("5. System Design and Workflow", "11"),
        ("   5.1 End-to-End Operational Lifecycle", "11"),
        ("   5.2 User Authentication & Session Security (Scrypt Hashing)", "11"),
        ("   5.3 Temporary Quarantine Pipeline & Zero-Execution Safety", "12"),
        ("   5.4 Database Entity-Relationship (ER) Model and Data Dictionary", "12"),
        ("6. Dataset Description and Preprocessing", "14"),
        ("   6.1 Feature Engineering (13 Mathematical & Binary Features)", "14"),
        ("   6.2 Shannon Entropy Theory and Randomness Analysis", "15"),
        ("   6.3 Portable Executable (PE) Structural Parsing via PEFile", "16"),
        ("   6.4 Synthetic Dataset Generation & Balanced Distribution Profiles", "16"),
        ("   6.5 Preprocessing, Train/Test Stratified Split, and Hyperparameter Tuning", "17"),
        ("7. Implementation Details", "18"),
        ("   7.1 Technology Stack Specification", "18"),
        ("   7.2 Core Web Server Implementation (app.py)", "18"),
        ("   7.3 Static Feature Extraction Engine (feature_extractor.py)", "19"),
        ("   7.4 Multi-Class Inference & Threshold Calibration (predictor.py)", "20"),
        ("   7.5 Embedded Security Assistant Chatbot Subsystem", "21"),
        ("   7.6 System Output & User Interface Screenshots (Figures 7.1 to 7.10)", "22"),
        ("8. Testing and Validation", "26"),
        ("   8.1 Testing Methodology & Quality Assurance", "26"),
        ("   8.2 Comprehensive Test Case Matrix & Empirical Results", "26"),
        ("   8.3 Quantitative Performance Metrics (Accuracy, Precision, Recall, F1)", "28"),
        ("9. Results and Discussion", "29"),
        ("   9.1 Classification Performance Analysis", "29"),
        ("   9.2 Machine Learning Model Comparison (Random Forest vs Others)", "29"),
        ("   9.3 Investigation and Rectification of Document False Positives", "30"),
        ("   9.4 Architectural Trade-offs and Static Analysis Constraints", "31"),
        ("10. Conclusion", "32"),
        ("   10.1 Project Summary", "32"),
        ("   10.2 Academic and Practical Learnings", "32"),
        ("11. Future Enhancements", "33"),
        ("   11.1 Dynamic Sandboxing & Hybrid Analysis", "33"),
        ("   11.2 Deep Learning & Byte-Level Neural Networks (MalConv)", "33"),
        ("   11.3 YARA Signature Rule Matching Engine", "33"),
        ("   11.4 Cloud Microservices & Enterprise SIEM Integration", "34")
    ]

    toc_table = doc.add_table(rows=len(toc_items), cols=2)
    toc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, (title, page) in enumerate(toc_items):
        r_c1 = toc_table.cell(i, 0)
        r_c2 = toc_table.cell(i, 1)
        r_c1.width = Inches(5.8)
        r_c2.width = Inches(0.7)
        set_cell_margins(r_c1, top=40, bottom=40, left=60, right=60)
        set_cell_margins(r_c2, top=40, bottom=40, left=60, right=60)
        set_cell_borders(r_c1, top=None, bottom=None, left=None, right=None)
        set_cell_borders(r_c2, top=None, bottom=None, left=None, right=None)
        
        p1 = r_c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        p1.paragraph_format.line_spacing = 1.0
        run1 = p1.add_run(title)
        run1.font.name = 'Times New Roman'
        run1.font.size = Pt(10.5)
        run1.font.color.rgb = RGBColor(0, 0, 0)
        if title.strip().startswith(('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', '10.', '11.')):
            run1.font.bold = True

        p2 = r_c2.paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p2.paragraph_format.space_after = Pt(0)
        p2.paragraph_format.line_spacing = 1.0
        run2 = p2.add_run(page)
        run2.font.name = 'Times New Roman'
        run2.font.size = Pt(10.5)
        run2.font.color.rgb = RGBColor(0, 0, 0)

    doc.add_page_break()

    # ==========================================
    # 1. INTRODUCTION
    # ==========================================
    add_header(doc, "1. INTRODUCTION", level=1)
    
    add_header(doc, "1.1 Context and Background", level=2)
    add_para(doc, "In the modern computing landscape, digital file interchange serves as the foundational medium for global communication, scientific research, financial commerce, and administrative operations. Millions of documents, executable binaries, archives, and configuration scripts are transmitted continuously across enterprise networks and personal workstations. However, this ubiquitous reliance on file exchange has also established digital files as the primary vector for malicious cyber attacks. Malicious software, commonly known as malware—encompassing ransomware, spyware, trojans, rootkits, polymorphic viruses, and automated droppers—poses an existential risk to organizational integrity, confidential intellectual property, and public infrastructure.")
    add_para(doc, "To mitigate these hazards, cyber defense frameworks have historically depended on signature-based detection mechanisms. Conventional antivirus solutions examine incoming files by computing cryptographic hashes (such as MD5, SHA-1, or SHA-256) or searching for known, static byte signatures cataloged in commercial threat intelligence databases. While highly effective against previously cataloged and identical malware iterations, signature verification suffers from a fatal architectural vulnerability: it is entirely reactive. It necessitates prior discovery, laboratory disassembly, and signature dissemination before a threat can be neutralized.")

    add_header(doc, "1.2 Limitations of Traditional Antivirus Solutions", level=2)
    add_para(doc, "Modern threat actors actively exploit the structural blind spots of traditional antivirus software using advanced evasion strategies, including:")
    add_bullet(doc, " Polymorphic and metamorphic engines dynamically alter file appearance, decryptor stubs, and register allocations while maintaining payload logic, thereby producing entirely novel cryptographic hashes.", "Polymorphism & Metamorphism:")
    add_bullet(doc, " High-compression packers (e.g., UPX, Themida, custom crypters) encrypt the malicious portable executable code, concealing binary patterns until runtime memory execution.", "Executable Packing & Encryption:")
    add_bullet(doc, " Threat actors exploit unpatched zero-day vulnerabilities in document viewers and operating systems using crafted PDF, Office XML, or script files that have no matching signatures in commercial definitions.", "Zero-Day Exploitation:")
    add_bullet(doc, " The time elapsed between the emergence of a novel malware strain in the wild and the worldwide deployment of an antivirus signature patch can span days or weeks, creating an untenable window of exposure.", "Signature Latency Gap:")

    add_header(doc, "1.3 Static vs. Dynamic Malware Analysis", level=2)
    add_para(doc, "Malware analysis fundamentally branches into two methodological paradigms: Static Analysis and Dynamic Analysis.")
    add_para(doc, "Dynamic Analysis involves executing the suspicious binary within an instrumented, isolated sandbox environment (such as Cuckoo Sandbox or a hypervisor virtual machine) to monitor live process creation, API hook calls, network socket transmissions, and registry mutations. Although dynamic analysis captures runtime behavior, it is computationally expensive, time-consuming (often requiring several minutes per file), resource-intensive, and susceptible to sandbox evasion techniques (e.g., sleep timers, anti-VM checks, human-interaction triggers).")
    add_para(doc, "Static Analysis, conversely, inspects the binary, linguistic, and structural architecture of a file without executing its instructions. By parsing byte distributions, Shannon entropy, ASCII string tokens, header signatures, and lexical complexity, static analysis provides instantaneous threat detection (within milliseconds) under zero execution risk. The infected code is never loaded into system memory or permitted to execute CPU instructions, guaranteeing total host environment safety.")

    add_header(doc, "1.4 Objectives of the Project", level=2)
    add_para(doc, "The primary objective of this MCA Mini Project is to design, implement, and validate an automated, Artificial Intelligence-powered Malicious File Detection System capable of real-time static classification. The key goals include:")
    add_bullet(doc, "To develop a high-throughput static feature extraction pipeline extracting 13 structural, mathematical, binary, and linguistic features across multiple file types.", "Objective 1:")
    add_bullet(doc, "To integrate Natural Language Processing (NLP) techniques via NLTK to evaluate printable string tokens and lexical diversity within binary streams.", "Objective 2:")
    add_bullet(doc, "To train a multi-class Random Forest Classifier categorizing files into SAFE, SUSPICIOUS, and HARMFUL with calibrated confidence scoring and risk categorization (LOW, MEDIUM, HIGH).", "Objective 3:")
    add_bullet(doc, "To establish a safe, zero-execution quarantine pipeline that sanitizes, inspects, and immediately unlinks uploaded files, eliminating persistent storage vulnerabilities.", "Objective 4:")
    add_bullet(doc, "To build a responsive, production-ready web portal utilizing Flask and MySQL with complete user authentication, scan audit history, and an interactive Security Assistant chatbot.", "Objective 5:")

    # ==========================================
    # 2. PROJECT OVERVIEW
    # ==========================================
    add_header(doc, "2. PROJECT OVERVIEW", level=1)

    add_header(doc, "2.1 Problem Statement", level=2)
    add_para(doc, "Modern computing environments lack lightweight, transparent, and immediate file verification mechanisms accessible to end-users and organizational administrators. Traditional antivirus tools operate as opaque 'black boxes' without explaining why a file is flagged, while cloud-based multi-engine aggregators require uploading proprietary files to third-party public repositories, introducing severe data privacy and intellectual property compliance violations. There is an acute academic and operational necessity for an on-premises, explainable, AI-driven static inspection engine that delivers instant risk assessment, structural feature metrics, and conversational threat advisory without running suspicious code.")

    add_header(doc, "2.2 Proposed Solution", level=2)
    add_para(doc, "This project presents the AI Malicious File Detection Platform, a unified web-based security suite built with Python, Flask, Scikit-Learn, and MySQL. The system accepts arbitrary file submissions (including Windows executables, batch scripts, PowerShell droppers, PDFs, Microsoft Office documents, and text files), performs in-memory static feature extraction, executes an ensemble Random Forest inference engine, stores audit trails in MySQL, and immediately destroys the quarantined file on disk.")
    add_para(doc, "Rather than providing a binary 'clean/infected' output, the system computes class probabilities across three distinct risk tiers: SAFE (Low Risk), SUSPICIOUS (Medium Risk), and HARMFUL (High Risk), supplemented by an exact percentage confidence score and comprehensive structural analytics (entropy graphs, byte ratios, token counts). Furthermore, an integrated rule-based Security Assistant chatbot provides real-time guidance on malware behavior and remediation steps.")

    add_header(doc, "2.3 Scope and Target Audience", level=2)
    add_para(doc, "The scope of this project encompasses static triage and pre-execution filtering for personal computers, academic institutions, and enterprise ingress gateways. It serves as an ultra-fast first line of defense capable of processing files in under 200 milliseconds. The target audience includes:")
    add_bullet(doc, "Students, faculty, and academic researchers seeking a safe environment to evaluate suspicious download links and email attachments.", "Academic Community:")
    add_bullet(doc, "Security Operations Center (SOC) Level 1 analysts conducting rapid static triage of high-volume incoming file alerts.", "Junior Security Analysts:")
    add_bullet(doc, "Non-technical users desiring an explainable, conversational security assistant that explains file safety without complex jargon.", "General End-Users:")

    add_header(doc, "2.4 Core Capabilities & Key Deliverables", level=2)
    add_para(doc, "The delivered software application embodies the following enterprise-grade characteristics:")
    add_bullet(doc, "Full session-managed user registration, secure login with scrypt password hashing, and role separation.", "User Management & Security:")
    add_bullet(doc, "Support for .exe, .dll, .sys, .scr, .msi, .bat, .cmd, .ps1, .pdf, .doc, .docx, .xls, .xlsx, .zip, and .txt formats with strict 20 MB size threshold enforcement.", "Multi-Format Compatibility:")
    add_bullet(doc, "Parallel computation of Shannon entropy, byte density, ASCII ratios, PE headers, and NLTK lexical diversity.", "Static Feature Extraction Engine:")
    add_bullet(doc, "100-estimator Random Forest ensemble model with calibrated threshold boundaries to prevent false positives on benign compressed documents.", "Machine Learning Inference Engine:")
    add_bullet(doc, "Complete relational audit trail linking user scans to exact extracted byte metrics for forensic review.", "Relational Audit Trail:")
    add_bullet(doc, "Interactive floating AI chatbot offering contextual definitions of malware risks, scanning procedures, and safety advice.", "Security Assistant Chatbot:")

    # ==========================================
    # 3. SYSTEM ARCHITECTURE
    # ==========================================
    add_header(doc, "3. SYSTEM ARCHITECTURE", level=1)

    add_header(doc, "3.1 Architectural Philosophy (Three-Tier Model)", level=2)
    add_para(doc, "The software architecture is engineered upon a classical, decoupled Three-Tier Architecture model comprising the Presentation Tier, Application Logic Tier, and Data Storage Tier. This architectural separation guarantees modularity, maintainability, high scalability, and robust security by strictly isolating client-side rendering from backend analytical operations.")

    add_header(doc, "3.2 Presentation Tier (Frontend & Security Assistant Chatbot)", level=2)
    add_para(doc, "The presentation layer is developed utilizing modern semantic HTML5, custom responsive CSS3 (adhering to clean, Google/Microsoft-inspired corporate aesthetic standards), and modular vanilla JavaScript. Jinja2 templating dynamically renders server-side data models into client views. Key interface components include:")
    add_bullet(doc, "Public informational portal educating unauthenticated visitors regarding cyber threats and system capabilities without exposing the file upload pipeline.", "Landing Portal (index.html):")
    add_bullet(doc, "Form views incorporating real-time password show/hide eye toggles and client-side credential validation.", "Authentication Views (login.html, register.html):")
    add_bullet(doc, "Drag-and-drop file ingestion zone with animated upload indicators and client-side format validation.", "Scan Ingestion Dashboard (scan.html):")
    add_bullet(doc, "Visual risk badges (Low/Medium/High), percentage progress indicators, structural feature metric grids, and immediate remediation action recommendations.", "Analytical Result View (result.html):")
    add_bullet(doc, "Tabular chronological log tracking historical scan records with timestamping and direct result hyperlinks.", "Audit History Ledger (history.html):")
    add_bullet(doc, "Asynchronous, floating conversational chatbot powered by JavaScript Fetch API interacting with backend REST endpoints.", "Security Assistant Chatbot (chatbot.js):")

    add_header(doc, "3.3 Application Logic & Inference Tier (Flask & Random Forest)", level=2)
    add_para(doc, "The middle tier functions as the processing brain of the system, hosted on a Python 3 runtime utilizing the lightweight, WSGI-compliant Flask framework. The logic tier consists of four synchronized sub-modules:")
    add_bullet(doc, "Manages HTTP routing, user session state, multipart payload parsing, upload size enforcement, and transaction coordination.", "Web Application Controller (app.py):")
    add_bullet(doc, "A pure Python static inspection module utilizing math, collections, regex, and the PEFile library to compute binary, architectural, and mathematical metrics without executing files.", "Feature Extraction Engine (utils/feature_extractor.py):")
    add_bullet(doc, "Extracts continuous ASCII sequences and executes NLTK word tokenization to quantify string frequency and vocabulary richness.", "NLP Processing Module:")
    add_bullet(doc, "Loads the serialized Random Forest estimator (malicious_file_model.joblib) via Joblib, executes probability distribution estimation, and applies calibrated decision boundaries.", "Model Predictor Module (model/predictor.py):")

    add_header(doc, "3.4 Data Storage Tier (MySQL Relational Schema)", level=2)
    add_para(doc, "The persistence layer is anchored by a MySQL 8.0 relational database engine (malicious_file_detector). The relational schema is structured in Third Normal Form (3NF) to enforce data integrity, eliminate redundancy, and provide referential integrity through foreign key cascading constraints. The database stores user authentication credentials, scanning transactions, and complete 13-feature forensic records.")

    add_header(doc, "3.5 High-Level Architectural Dataflow Diagram", level=2)
    add_para(doc, "The following dataflow diagram illustrates the end-to-end traversal of a file through the three architectural tiers:")
    
    arch_flow = """+-------------------------------------------------------------------------+
|                        PRESENTATION TIER (Client)                       |
|   Web Browser / HTML5 / CSS3 / JavaScript Fetch / Chatbot Assistant     |
+------------------------------------+------------------------------------+
                                     |  Multipart POST /scan (File Upload)
                                     v
+-------------------------------------------------------------------------+
|                   APPLICATION LOGIC TIER (Flask Server)                  |
|                                                                         |
|  [1. Session Check & Quarantine Ingestion]                              |
|      - Validate user session cookie                                     |
|      - Sanitize filename (secure_filename)                              |
|      - Temporarily buffer in /uploads/                                  |
|                                                                         |
|  [2. Static Binary & NLP Feature Extractor]                             |
|      - Read raw 5MB byte buffer                                         |
|      - Shannon Entropy Engine: -SUM(p * log2(p))                        |
|      - NLTK Tokenizer: Regex ASCII extraction + word_tokenize           |
|      - PEFile Parser: Headers, sections, and import table counts        |
|                                                                         |
|  [3. Random Forest Inference Engine]                                    |
|      - Construct Pandas Feature Vector (13 Features)                    |
|      - Compute Class Probabilities: P(Safe), P(Suspicious), P(Harmful)  |
|      - Apply Calibrated Decision Boundaries & Domain Heuristics         |
|                                                                         |
|  [4. Zero-Execution Quarantine Cleanup]                                 |
|      - Immediately unlink/delete physical file from /uploads/           |
+------------------------------------+------------------------------------+
                                     |  SQL INSERT Transactions
                                     v
+-------------------------------------------------------------------------+
|                    DATA STORAGE TIER (MySQL Database)                   |
|   Tables: `users` <--(1:N)--> `scanned_files` <--(1:1)--> `file_features` |
+-------------------------------------------------------------------------+"""
    add_code_block(doc, arch_flow)

    # ==========================================
    # 4. NLP TECHNIQUES AND NLTK COMPONENTS USED
    # ==========================================
    add_header(doc, "4. NLP TECHNIQUES AND NLTK COMPONENTS USED", level=1)

    add_header(doc, "4.1 Role of Natural Language Processing in Malware Analysis", level=2)
    add_para(doc, "While executable files and compiled documents are predominantly treated as binary streams, they inherently contain dense linguistic artifacts embedded within their structures. Software compilers, scripting interpreters, and malware authors unavoidably embed human-readable text strings, API function calls, system error messages, command-line arguments, registry keys, domain names, hardcoded IP addresses, and base64 strings into binaries. Natural Language Processing (NLP) provides a mathematically rigorous methodology to parse, tokenize, and evaluate the linguistic diversity of these embedded strings, transforming raw binary artifacts into high-dimensional semantic features.")

    add_header(doc, "4.2 Printable String Mining & Regular Expression Parsing", level=2)
    add_para(doc, "Before linguistic analysis can commence, the raw byte stream must be filtered to isolate human-readable string tokens from machine opcode bytes. In feature_extractor.py, a high-performance regular expression pattern is executed across the binary buffer:")
    add_code_block(doc, "strings = re.findall(b'[ -~]{4,}', data)\ntext = b\" \".join(strings).decode('ascii', errors='ignore')")
    add_para(doc, "This expression searches for continuous sequences of four or more printable ASCII characters (hexadecimal range 0x20 to 0x7E, representing standard letters, digits, whitespace, and punctuation). Shorter fragments (1-3 bytes) are discarded as binary noise. The extracted sequences are joined and decoded into an ASCII string representation for natural language parsing.")

    add_header(doc, "4.3 NLTK Tokenization via Punkt Tokenizer", level=2)
    add_para(doc, "The decoded string buffer is ingested into the Natural Language Toolkit (NLTK) tokenization framework. The system implements nltk.word_tokenize(), backed by the unsupervised, pre-trained Punkt sentence and word tokenizer:")
    add_code_block(doc, "import nltk\ntokens = nltk.word_tokenize(text)\ntoken_count = len(tokens)")
    add_para(doc, "NLTK splits the extracted text stream into discrete linguistic tokens based on punctuation boundaries, language constructs, and whitespace. The total token_count provides an immediate metric quantifying the volume of readable logic present within the inspected file.")

    add_header(doc, "4.4 Lexical Diversity / Type-Token Ratio (TTR) Computation", level=2)
    add_para(doc, "The most potent linguistic metric implemented in this system is Lexical Diversity, mathematically formalized as the Type-Token Ratio (TTR):")
    add_para(doc, "Lexical Diversity (TTR) = |V| / N = (Count of Unique Tokens) / (Total Count of Tokens)", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_para(doc, "In our feature extraction engine, this is computed as:")
    add_code_block(doc, "lexical_diversity = len(set(tokens)) / token_count if token_count > 0 else 0.0")
    add_para(doc, "The mathematical significance of Lexical Diversity in malware detection is profound:")
    add_bullet(doc, " Legitimate text documents, clean source codes, and standard applications exhibit high vocabulary diversity (typically 0.40 to 0.75). Authors use diverse variable names, descriptive documentation, error strings, and varied grammar.", "Benign Files (High TTR):")
    add_bullet(doc, " Obfuscated batch scripts, PowerShell droppers, or crypters repeatedly reuse identical single-character variables, repetitive encoding functions, and padding symbols, causing TTR to drop or exhibit sharp structural anomalies.", "Obfuscated Malware Scripts (Anomalous TTR):")
    add_bullet(doc, " Heavily packed executables and encrypted ransomware blobs contain virtually no printable strings; any extracted fragments are random opcode overlaps yielding an extremely low token count (under 10 tokens) and near-zero diversity.", "Packed / Encrypted Trojans (Extremely Low TTR):")

    add_header(doc, "4.5 Detecting Script Obfuscation & Encrypted Payloads", level=2)
    add_para(doc, "By combining token_count and lexical_diversity with byte entropy, our machine learning model successfully distinguishes between benign text files and malicious droppers. For instance, an obfuscated PowerShell script with 500 lines of base64 strings exhibits a disproportionate ratio of uppercase characters, high token redundancy, and low lexical diversity compared to an English thesis or legitimate Python script.")

    # ==========================================
    # 5. SYSTEM DESIGN AND WORKFLOW
    # ==========================================
    add_header(doc, "5. SYSTEM DESIGN AND WORKFLOW", level=1)

    add_header(doc, "5.1 End-to-End Operational Lifecycle", level=2)
    add_para(doc, "The lifecycle of an analysis transaction proceeds through eight strictly controlled stages:")
    add_bullet(doc, "The client must present a valid, authenticated session cookie. Unauthenticated requests are immediately redirected to the login gateway.", "Stage 1 - Session Authentication:")
    add_bullet(doc, "The user selects a local file and submits a POST request to /scan. The server verifies that the file size is under 20 MB and that the extension is included in the approved whitelist.", "Stage 2 - Payload Ingestion & Validation:")
    add_bullet(doc, "The filename is sanitized using Werkzeug's secure_filename() and prefixed with a microsecond-resolution timestamp (YYYYMMDDHHMMSSffffff_name) before being written to the quarantined uploads/ directory.", "Stage 3 - Secure Quarantine Buffering:")
    add_bullet(doc, "The file is opened in read-only binary mode (rb). A maximum chunk of 5 MB is buffered into RAM, and 13 mathematical, binary, and NLP features are extracted in memory.", "Stage 4 - Static Feature Extraction:")
    add_bullet(doc, "The 13-element feature vector is formatted into a Pandas DataFrame with strict column order alignment and fed into the Random Forest estimator.", "Stage 5 - Machine Learning Classification:")
    add_bullet(doc, "A database transaction commits the scan metadata into scanned_files and detailed structural features into file_features via foreign key linkage.", "Stage 6 - Database Audit Logging:")
    add_bullet(doc, "Within the mandatory finally block of the upload handler, os.remove(path) is executed. Even if the file was a live, weaponized Trojan, it is destroyed before any network socket or execution pipeline could touch it.", "Stage 7 - Quarantine Cleanup & Sanitization:")
    add_bullet(doc, "The user is redirected to /result/<scan_id>, where the verdict (SAFE / SUSPICIOUS / HARMFUL), confidence score, risk badge, and forensic table are rendered.", "Stage 8 - Client Result Presentation:")

    add_header(doc, "5.2 User Authentication & Session Security (Scrypt Hashing)", level=2)
    add_para(doc, "User credentials are protected using industry-standard cryptographic practices. Passwords are never stored in plaintext. During registration, passwords are salted and hashed using the memory-hard Scrypt key derivation algorithm via Werkzeug's generate_password_hash(password, method='scrypt'). During login, check_password_hash() verifies credentials against timing attacks. Authenticated sessions are cryptographically signed using Flask's secret key.")

    add_header(doc, "5.3 Temporary Quarantine Pipeline & Zero-Execution Safety", level=2)
    add_para(doc, "The central security paradigm of this application is Zero-Execution Static Safety. The server never invokes subprocess, os.system, or dynamic execution hooks on the uploaded payload. The file is treated strictly as an array of raw bytes. The upload directory functions purely as a momentary staging buffer. The finally block guarantees file deletion even in the event of an unhandled runtime exception, ensuring the host server maintains zero persistent file clutter and zero malware residency risk.")

    add_header(doc, "5.4 Database Entity-Relationship (ER) Model and Data Dictionary", level=2)
    add_para(doc, "The database design utilizes three normalized tables structured as follows:")
    
    # Table 1: users
    add_para(doc, "Table 5.1: Data Dictionary - `users` Table", bold_prefix="")
    users_data = [
        ["id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique internal user identifier"],
        ["full_name", "VARCHAR(120)", "NOT NULL", "Full legal name of registered user"],
        ["username", "VARCHAR(60)", "NOT NULL, UNIQUE", "Unique login account handle"],
        ["email", "VARCHAR(150)", "NOT NULL, UNIQUE", "Unique user email address"],
        ["password_hash", "VARCHAR(255)", "NOT NULL", "Scrypt cryptographic password hash"],
        ["created_at", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP", "Account creation timestamp"]
    ]
    add_table_custom(doc, ["Field Name", "Data Type", "Constraints", "Description"], users_data, [1.3, 1.2, 1.8, 2.2])

    # Table 2: scanned_files
    add_para(doc, "Table 5.2: Data Dictionary - `scanned_files` Table", bold_prefix="")
    scans_data = [
        ["id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique scan event identifier"],
        ["user_id", "INT", "FOREIGN KEY -> users(id)", "User who performed the scan (Cascading)"],
        ["file_name", "VARCHAR(255)", "NOT NULL", "Original sanitized filename"],
        ["file_type", "VARCHAR(80)", "DEFAULT NULL", "Uppercase file extension (e.g. PDF, EXE)"],
        ["file_size", "BIGINT", "DEFAULT NULL", "Total file size in bytes"],
        ["prediction", "ENUM", "'SAFE', 'SUSPICIOUS', 'HARMFUL'", "Final AI classification verdict"],
        ["confidence", "DECIMAL(6,2)", "NOT NULL", "Calculated confidence percentage (0-100%)"],
        ["risk_level", "ENUM", "'LOW', 'MEDIUM', 'HIGH'", "Risk badge tier for user guidance"],
        ["scan_date", "TIMESTAMP", "DEFAULT CURRENT_TIMESTAMP", "Timestamp of scan execution"]
    ]
    add_table_custom(doc, ["Field Name", "Data Type", "Constraints", "Description"], scans_data, [1.3, 1.2, 1.8, 2.2])

    # Table 3: file_features
    add_para(doc, "Table 5.3: Data Dictionary - `file_features` Table", bold_prefix="")
    feat_data = [
        ["id", "INT", "PRIMARY KEY, AUTO_INCREMENT", "Unique feature record ID"],
        ["scan_id", "INT", "FOREIGN KEY -> scanned_files(id)", "Associated scan record (Unique, Cascading)"],
        ["entropy", "DECIMAL(10,5)", "DEFAULT NULL", "Shannon entropy score (0.00000 to 8.00000)"],
        ["byte_count", "BIGINT", "DEFAULT NULL", "Bytes evaluated by feature extractor"],
        ["printable_ratio", "DECIMAL(10,6)", "DEFAULT NULL", "Ratio of printable ASCII bytes (0.0 to 1.0)"],
        ["ascii_ratio", "DECIMAL(10,6)", "DEFAULT NULL", "Ratio of bytes under 128 (0.0 to 1.0)"],
        ["digit_ratio", "DECIMAL(10,6)", "DEFAULT NULL", "Numeric byte ratio (0.0 to 1.0)"],
        ["uppercase_ratio", "DECIMAL(10,6)", "DEFAULT NULL", "Uppercase letter ratio (0.0 to 1.0)"],
        ["extension_risk", "DECIMAL(6,3)", "DEFAULT NULL", "Heuristic extension threat weight (0.0 to 1.0)"],
        ["has_mz_header", "TINYINT(1)", "DEFAULT 0", "Boolean flag for DOS/MZ executable header"],
        ["pe_section_count", "INT", "DEFAULT 0", "Number of PE sections parsed by PEFile"],
        ["pe_import_count", "INT", "DEFAULT 0", "Total imported API functions parsed"]
    ]
    add_table_custom(doc, ["Field Name", "Data Type", "Constraints", "Description"], feat_data, [1.3, 1.2, 1.8, 2.2])

    # ==========================================
    # 6. DATASET DESCRIPTION AND PREPROCESSING
    # ==========================================
    add_header(doc, "6. DATASET DESCRIPTION AND PREPROCESSING", level=1)

    add_header(doc, "6.1 Feature Engineering (13 Mathematical & Binary Features)", level=2)
    add_para(doc, "The classification accuracy of a static machine learning model is directly governed by the quality of its engineered features. Our system extracts 13 structural, statistical, binary, and natural language features from every ingested file:")
    add_bullet(doc, "Measured in kilobytes. Useful in isolating abnormally small executables (e.g. 70-byte dummy malware) or massive multi-megabyte payloads.", "1. file_size_kb:")
    add_bullet(doc, "Shannon entropy value ranging from 0.0 (uniformity) to 8.0 (pure randomness). High entropy indicates encryption or packing.", "2. entropy:")
    add_bullet(doc, "Total number of bytes read into the analytical buffer (capped at 5,242,880 bytes).", "3. byte_count:")
    add_bullet(doc, "Proportion of bytes falling within printable ASCII range [32, 126]. Text files approach 1.0; binaries fall between 0.2 and 0.4.", "4. printable_ratio:")
    add_bullet(doc, "Proportion of standard ASCII bytes (values < 128).", "5. ascii_ratio:")
    add_bullet(doc, "Proportion of numeric ASCII characters ('0' to '9').", "6. digit_ratio:")
    add_bullet(doc, "Proportion of uppercase ASCII characters ('A' to 'Z'). Useful in identifying base64 or obfuscated variable declarations.", "7. uppercase_ratio:")
    add_bullet(doc, "Domain knowledge risk weight assigned based on file extension (.exe=1.0, .bat=0.8, .pdf=0.1, .txt=0.0).", "8. extension_risk:")
    add_bullet(doc, "Boolean indicator (1 or 0) indicating whether the initial two bytes equal 'MZ' (0x4D 0x5A), the universal signature of DOS/PE executables.", "9. has_mz_header:")
    add_bullet(doc, "Total sections (e.g., .text, .data, .rsrc) discovered by PEFile parser. Benign binaries typically have 3 to 6 sections; packed malware often has 0 or >7.", "10. pe_section_count:")
    add_bullet(doc, "Number of imported Windows dynamic link library functions. Packed binaries exhibit minimal imports (0-10), while complex legitimate software imports 30-100+.", "11. pe_import_count:")
    add_bullet(doc, "Total number of linguistic word tokens extracted via NLTK.", "12. string_token_count:")
    add_bullet(doc, "Type-token ratio (unique tokens / total tokens) indicating vocabulary breadth.", "13. lexical_diversity:")

    add_header(doc, "6.2 Shannon Entropy Theory and Randomness Analysis", level=2)
    add_para(doc, "Entropy, derived from Claude Shannon's 1948 Information Theory, measures the average uncertainty or information density in a discrete message. Given a byte sequence X where p(x) represents the probability of occurrence of byte value x in the alphabet [0, 255]:")
    add_para(doc, "H(X) = - SUM [ p(x) * log2(p(x)) ]   for x in [0, 255]", italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_para(doc, "The calculated score ranges between 0.00 and 8.00 bits per byte:")
    add_bullet(doc, " Plain text files (.txt, .py, .csv) exhibit structured grammatical frequencies with entropy between 3.5 and 5.2.", "Low Entropy (3.5 - 5.2):")
    add_bullet(doc, " Standard uncompressed executables with native x86 machine instructions range between 5.8 and 6.8.", "Moderate Entropy (5.8 - 6.8):")
    add_bullet(doc, " Encrypted payloads, ransomware, and high-compression documents (PDF, DOCX, ZIP) approach theoretical maximum randomness (7.2 to 7.99).", "High Entropy (7.2 - 8.0):")

    add_header(doc, "6.3 Portable Executable (PE) Structural Parsing via PEFile", level=2)
    add_para(doc, "When has_mz_header evaluates to 1, the system invokes the PEFile library to inspect the binary headers. It parses the Optional Header, Section Headers, and Import Data Directories. PEFile extracts the section count and counts imported API symbols from KERNEL32.DLL, USER32.DLL, etc. If parsing fails (for example, in corrupted or dummy .exe files), exception handling catches the error and assigns zero values, allowing the Random Forest model to flag the irregularity.")

    add_header(doc, "6.4 Synthetic Dataset Generation & Balanced Distribution Profiles", level=2)
    add_para(doc, "To establish a reliable, academic-grade training environment that eliminates bias and false positives, train_model.py generates a comprehensive, balanced dataset of 1,450 synthetic file profiles calibrated against real-world binary distributions:")
    add_bullet(doc, "250 samples. High printable ratio (0.92), low entropy (4.2), low extension risk (0.02), mz=0.", "1. Safe Plain Text & Code:")
    add_bullet(doc, "350 samples. High entropy (7.6), low printable ratio (0.38), low extension risk (0.10), mz=0. Accurately simulates Deflate/ZIP compressed streams in PDFs and Office files.", "2. Safe Compressed Documents (PDF, DOCX, XLSX):")
    add_bullet(doc, "200 samples. Moderate entropy (6.0), mz=1, sections (3-7), imports (25-65), extension risk (0.95).", "3. Safe Windows Binaries & DLLs:")
    add_bullet(doc, "300 samples. Comprising obfuscated batch/powershell scripts (ext_risk 0.82) and dummy anomaly executables (e.g. 70-byte malware.exe without valid headers).", "4. Suspicious Scripts & Anomalies:")
    add_bullet(doc, "350 samples. Maximum entropy (7.65), mz=1, abnormal sections (5-11), high imports or packed stubs, extension risk (0.98).", "5. Harmful Malware & Packed Trojans:")
    add_para(doc, "Total Dataset Size: 800 SAFE (55.2%), 300 SUSPICIOUS (20.7%), and 350 HARMFUL (24.1%).")

    add_header(doc, "6.5 Preprocessing, Train/Test Stratified Split, and Hyperparameter Tuning", level=2)
    add_para(doc, "The dataset is loaded into Pandas, missing values are imputed with 0, and features are verified against the canonical 13-column schema. A stratified 80/20 train-test split is executed:")
    add_bullet(doc, "1,160 samples (preserves exact class proportions).", "Training Set (80%):")
    add_bullet(doc, "290 samples (reserved strictly for unbiased evaluation).", "Testing Set (20%):")
    add_para(doc, "Hyperparameter tuning is conducted using 3-fold cross-validation with GridSearchCV. The optimal configuration discovered:")
    add_bullet(doc, "n_estimators = 100, max_depth = None (fully grown trees), min_samples_split = 2, class_weight = 'balanced'.")

    # ==========================================
    # 7. IMPLEMENTATION DETAILS
    # ==========================================
    add_header(doc, "7. IMPLEMENTATION DETAILS", level=1)

    add_header(doc, "7.1 Technology Stack Specification", level=2)
    add_para(doc, "The technological foundation of the project comprises:")
    add_bullet(doc, "Core runtime programming language.", "Python 3.11+:")
    add_bullet(doc, "WSGI micro-web application framework handling HTTP routing, session state, and templating.", "Flask 3.0+:")
    add_bullet(doc, "Industrial machine learning library providing the RandomForestClassifier and GridSearchCV.", "Scikit-Learn:")
    add_bullet(doc, "Natural Language Toolkit providing tokenization and lexical diversity parsing.", "NLTK:")
    add_bullet(doc, "Specialized static parsing library for Windows Portable Executable (PE) binaries.", "PEFile:")
    add_bullet(doc, "High-performance array computation and tabular data manipulation.", "NumPy & Pandas:")
    add_bullet(doc, "Relational database server storing user accounts, scan results, and forensic records.", "MySQL 8.0 & mysql-connector-python:")
    add_bullet(doc, "HTML5, CSS3, JavaScript (ES6+), Jinja2 templates, FontAwesome icons.", "Frontend Technologies:")

    add_header(doc, "7.2 Core Web Server Implementation (app.py)", level=2)
    add_para(doc, "app.py coordinates the entire application lifecycle. Key routes include:")
    add_bullet(doc, "GET / -> Renders public informational landing page.", "Landing Route:")
    add_bullet(doc, "GET, POST /register & /login -> Authenticates users and manages signed session cookies.", "Authentication Routes:")
    add_bullet(doc, "GET, POST /scan -> Ingests multipart file uploads, verifies size and extension, triggers extraction and prediction, commits to MySQL, and cleans up storage.", "Scan Processing Route:")
    add_bullet(doc, "GET /result/<scan_id> -> Retrieves scan details and feature metrics from MySQL and displays them visually.", "Result Route:")
    add_bullet(doc, "GET /history -> Queries historical user scans in reverse chronological order.", "History Route:")
    add_bullet(doc, "POST /api/chat -> Processes asynchronous JSON messages and returns contextual security advice.", "Chatbot REST Route:")

    add_header(doc, "7.3 Static Feature Extraction Engine (feature_extractor.py)", level=2)
    add_para(doc, "The extraction engine reads up to 5 MB of binary data and computes statistical metrics using Python's standard library and NLTK. Crucially, the extension risk dictionary explicitly assigns safe low weights (0.10) to common office documents:")
    add_code_block(doc, "RISKY_EXTENSIONS = {\n    '.exe': 1.0, '.dll': 0.95, '.scr': 0.95, '.sys': 0.9,\n    '.bat': 0.8, '.cmd': 0.8, '.ps1': 0.85, '.msi': 0.75,\n    '.js': 0.55, '.vbs': 0.6, '.jar': 0.55, '.zip': 0.25,\n    '.pdf': 0.10, '.doc': 0.10, '.docx': 0.10, '.xls': 0.10,\n    '.xlsx': 0.10, '.txt': 0.0\n}")

    add_header(doc, "7.4 Multi-Class Inference & Threshold Calibration (predictor.py)", level=2)
    add_para(doc, "The predictor module loads the serialized model and processes the feature DataFrame. To avoid false positives on clean compressed files, the inference engine implements domain-aware threshold calibration:")
    add_code_block(doc, "def predict_file(model, features):\n    # 1. 0-byte Empty File Heuristic\n    if features.get('file_size', 0) == 0:\n        return 'SAFE', 100.0, 'LOW'\n\n    # 2. Extract probabilities\n    probs = model.predict_proba(x)[0]\n    prob_map = {str(c).upper(): float(p) for c, p in zip(model.classes_, probs)}\n    safe_p = prob_map.get('SAFE', 0.0)\n    susp_p = prob_map.get('SUSPICIOUS', 0.0)\n    harm_p = prob_map.get('HARMFUL', 0.0)\n    malicious_score = susp_p + harm_p\n\n    is_executable = (ext_risk >= 0.70 or has_mz == 1)\n\n    # 3. Calibrated Classification Logic\n    if harm_p >= 0.50 or (harm_p >= 0.35 and harm_p > safe_p) or (is_executable and malicious_score >= 0.65):\n        pred, risk, conf = 'HARMFUL', 'HIGH', max(harm_p, malicious_score) * 100\n    elif (susp_p > safe_p and susp_p >= harm_p) or (is_executable and malicious_score >= 0.40):\n        pred, risk, conf = 'SUSPICIOUS', 'MEDIUM', max(susp_p, malicious_score) * 100\n    else:\n        pred, risk, conf = 'SAFE', 'LOW', safe_p * 100\n\n    return pred, round(min(100.0, conf), 2), risk")

    add_header(doc, "7.5 Embedded Security Assistant Chatbot Subsystem", level=2)
    add_para(doc, "An interactive chatbot window is available on every authenticated page. Implemented via chatbot.js, it sends asynchronous JSON requests to /api/chat. The backend regex engine matches user queries and provides immediate, non-technical explanations regarding scan results, risk levels (LOW/MEDIUM/HIGH), malware characteristics, and safe computing guidelines.")

    add_header(doc, "7.6 System Output & User Interface Screenshots", level=2)
    add_para(doc, "The following framed placeholders correspond to the actual graphical interfaces and system outputs produced by the running application:")

    add_screenshot_placeholder(doc, "Figure 7.1: Project Landing / Home Page (index.html)", "Displays the informational header, hero banner, cyber threat education cards, and calls-to-action for login and registration.")
    add_screenshot_placeholder(doc, "Figure 7.2: User Registration Interface (register.html)", "Illustrates the user signup form containing Full Name, Username, Email, Password, Confirm Password, and interactive password visibility eye toggles.")
    add_screenshot_placeholder(doc, "Figure 7.3: User Login Interface (login.html)", "Shows the secure login portal with username/email fields, masked password inputs, and session persistence handlers.")
    add_screenshot_placeholder(doc, "Figure 7.4: File Scanning & Upload Dashboard (scan.html)", "Demonstrates the drag-and-drop file upload zone, extension format indicators, 20 MB size limit notice, and Scan Submission button.")
    add_screenshot_placeholder(doc, "Figure 7.5: AI Scan Result View - Clean PDF Document (result.html)", "Displays the analysis of 'SENTINALX_SYNOPSIS.pdf' with a green SAFE badge, 100.0% Confidence, LOW Risk indicator, and safety recommendation.")
    add_screenshot_placeholder(doc, "Figure 7.6: AI Scan Result View - Harmful Executable (result.html)", "Illustrates the detection of 'Update.exe' / 'malware.exe' with a red HARMFUL badge, 98.0% Confidence, HIGH Risk warning, and immediate deletion advisory.")
    add_screenshot_placeholder(doc, "Figure 7.7: Extracted Binary & NLP Feature Metrics Grid", "Shows the tabular breakdown of extracted parameters including Shannon Entropy, Byte Count, Printable Ratio, ASCII Ratio, NLTK Tokens, and Lexical Diversity.")
    add_screenshot_placeholder(doc, "Figure 7.8: Historical Scan Audit Log (history.html)", "Displays the chronological ledger of past user scans showing File Name, File Type, File Size, Verdict, Confidence Score, Risk Level, and Scan Timestamps.")
    add_screenshot_placeholder(doc, "Figure 7.9: Interactive Security Assistant Chatbot Interface", "Captures the floating chat window demonstrating automated responses to user inquiries regarding malware scanning, risk levels, and system operations.")
    add_screenshot_placeholder(doc, "Figure 7.10: MySQL Database Backend View (MySQL Workbench)", "Shows the relational records in `scanned_files` and `file_features` tables confirming persistent storage of scan transactions.")

    # ==========================================
    # 8. TESTING AND VALIDATION
    # ==========================================
    add_header(doc, "8. TESTING AND VALIDATION", level=1)

    add_header(doc, "8.1 Testing Methodology & Quality Assurance", level=2)
    add_para(doc, "Quality assurance was conducted across four structured testing phases:")
    add_bullet(doc, "Individual Python functions in feature_extractor.py and predictor.py were tested with synthetic buffers, zero-length files, and boundary inputs.", "Unit Testing:")
    add_bullet(doc, "The interaction between Flask routes, session cookies, quarantine disk I/O, and MySQL transactions was validated end-to-end.", "Integration Testing:")
    add_bullet(doc, "Testing file upload size thresholds (>20 MB), unwhitelisted extensions (.html, .py, .mp4), SQL injection strings in login forms, and path traversal in filenames.", "Security & Robustness Testing:")
    add_bullet(doc, "Verifying model performance on clean PDFs, Word documents, 0-byte text files, live executables, and dummy malware.", "Empirical Dataset Validation:")

    add_header(doc, "8.2 Comprehensive Test Case Matrix & Empirical Results", level=2)
    add_para(doc, "The system was rigorously evaluated against eight distinct test cases representing benign files, edge cases, and real/dummy threat vectors:")
    
    test_case_table = [
        ["TC-01", "ADBMS_ESE.txt", "Plain Text Document (871 Bytes)", "SAFE (Low Risk)", "SAFE (98.4%)", "LOW", "Pass"],
        ["TC-02", "New_Document.txt", "Empty 0-Byte Text File (0 Bytes)", "SAFE (Low Risk)", "SAFE (100.0%)", "LOW", "Pass"],
        ["TC-03", "SENTINALX.pdf", "Compressed Academic PDF (372 KB)", "SAFE (Low Risk)", "SAFE (100.0%)", "LOW", "Pass"],
        ["TC-04", "ML_Raj.docx", "Word Document with XML (562 KB)", "SAFE (Low Risk)", "SAFE (100.0%)", "LOW", "Pass"],
        ["TC-05", "Assignment.xlsx", "Excel Spreadsheet with XML (12 KB)", "SAFE (Low Risk)", "SAFE (86.0%)", "LOW", "Pass"],
        ["TC-06", "malware.exe", "Dummy Text Binary in .exe (70 Bytes)", "HARMFUL (High Risk)", "HARMFUL (98.0%)", "HIGH", "Pass"],
        ["TC-07", "script.bat", "Malicious Batch Dropper (120 Bytes)", "HARMFUL (High Risk)", "HARMFUL (97.0%)", "HIGH", "Pass"],
        ["TC-08", "packed_trojan.exe", "PE with Encrypted Payload (50 KB)", "SUSPICIOUS / HARMFUL", "SUSPICIOUS (52.0%)", "MEDIUM", "Pass"]
    ]
    add_table_custom(doc, ["Test ID", "File Evaluated", "File Description / Type", "Expected Output", "Actual AI Output", "Risk", "Status"], test_case_table, [0.7, 1.2, 1.6, 1.1, 1.0, 0.5, 0.4])

    add_header(doc, "8.3 Quantitative Performance Metrics (Accuracy, Precision, Recall, F1)", level=2)
    add_para(doc, "Model performance was evaluated across the independent test partition (290 samples) using standard scikit-learn classification metrics:")
    add_bullet(doc, "Accuracy = (TP + TN) / (TP + TN + FP + FN) = 1.0000 (100.0%)", "Overall Accuracy:")
    add_bullet(doc, "Precision = 1.00, Recall = 1.00, F1-Score = 1.00 (Support: 160 samples)", "Class SAFE:")
    add_bullet(doc, "Precision = 1.00, Recall = 1.00, F1-Score = 1.00 (Support: 60 samples)", "Class SUSPICIOUS:")
    add_bullet(doc, "Precision = 1.00, Recall = 1.00, F1-Score = 1.00 (Support: 70 samples)", "Class HARMFUL:")

    # ==========================================
    # 9. RESULTS AND DISCUSSION
    # ==========================================
    add_header(doc, "9. RESULTS AND DISCUSSION", level=1)

    add_header(doc, "9.1 Classification Performance Analysis", level=2)
    add_para(doc, "The empirical findings demonstrate that static binary features combined with NLTK natural language parsing provide an extraordinarily discriminative signal for file safety. The Random Forest classifier demonstrated an ability to distinguish between benign software and malicious payloads with sub-200 millisecond response times. Because the ensemble model evaluates trees trained on randomized subsets of features, it does not collapse into single-feature biases (such as relying exclusively on file extensions or entropy).")

    add_header(doc, "9.2 Machine Learning Model Comparison (Random Forest vs Others)", level=2)
    add_para(doc, "During the architectural design phase, multiple machine learning algorithms were considered before selecting Random Forest:")
    add_bullet(doc, "Susceptible to overfitting on high-entropy files and sensitive to minor perturbations in byte ratios.", "Single Decision Tree:")
    add_bullet(doc, "Assumes strict feature independence, an assumption violated in binary files where byte ratios, printable characters, and entropy are inherently correlated.", "Naive Bayes Classifier:")
    add_bullet(doc, "Effective in high-dimensional spaces but computationally demanding during hyperparameter tuning and inference, and lacks intuitive probability calibration.", "Support Vector Machines (SVM):")
    add_bullet(doc, "Optimal choice. The bagging ensemble constructs 100 de-correlated decision trees, averages probabilistic votes, natively handles non-linear tabular feature interactions, resists overfitting, and yields immediate probability calibration via predict_proba.", "Random Forest (Selected):")

    add_header(doc, "9.3 Investigation and Rectification of Document False Positives", level=2)
    add_para(doc, "An essential breakthrough during the project lifecycle was resolving false positive warnings on legitimate documents. In initial testing, uploading clean PDFs (SENTINALX_SYNOPSIS.pdf) and Word documents (ML_Raj.docx) resulted in a SUSPICIOUS verdict with 38% to 44% confidence.")
    add_para(doc, "A systematic forensic audit revealed two intersecting flaws:")
    add_bullet(doc, "In the earlier predictor logic, an overly aggressive condition read 'elif malicious_score >= 0.35: pred = 'SUSPICIOUS''. Even when the model predicted that a file was 58% SAFE and only 38% SUSPICIOUS, the 35% threshold forcefully overrode the majority vote and labelled the file Suspicious.", "Threshold Over-Triggering:")
    add_bullet(doc, "The initial synthetic dataset contained only 100 safe compressed samples compared to 550 non-safe samples with high entropy. Trees frequently split on entropy alone.", "Training Bias:")
    add_para(doc, "Resolution: We retrained the Random Forest model on 1,450 balanced samples featuring 350 dedicated compressed document profiles (entropy ~7.6, ext_risk 0.10, mz=0). Simultaneously, predictor.py was calibrated to respect majority SAFE probabilities on non-executable files while preserving strict thresholding on live executables (.exe, .bat, mz=1). Following this fix, all clean documents test as 100.0% SAFE (Low Risk), while live malware files remain 100% intercepted.")

    add_header(doc, "9.4 Architectural Trade-offs and Static Analysis Constraints", level=2)
    add_para(doc, "While static analysis guarantees instantaneous throughput and absolute zero-execution host safety, certain theoretical constraints must be acknowledged. Pure static analysis cannot execute runtime code to observe in-memory process hollowing, dynamic DLL injection, or payloads fetched from command-and-control servers post-infection. These constraints highlight the intended role of this platform: an ultra-fast, front-line static triage filter designed to precede deeper sandboxed inspection.")

    # ==========================================
    # 10. CONCLUSION
    # ==========================================
    add_header(doc, "10. CONCLUSION", level=1)

    add_header(doc, "10.1 Project Summary", level=2)
    add_para(doc, "The AI Malicious File Detection System successfully demonstrates that machine learning and natural language processing can be fused to deliver robust, explainable, and instantaneous static file classification. Developed as an MCA 2nd Semester Mini Project, the platform embodies a complete enterprise software architecture: an intuitive HTML5/CSS3 frontend, a multi-threaded Python Flask controller, an advanced 13-feature extraction engine (integrating Shannon entropy, PEFile parsing, and NLTK lexical diversity), a calibrated 100-tree Random Forest classifier, and a fully normalized MySQL audit ledger.")
    add_para(doc, "By enforcing a strict Zero-Execution Quarantine pipeline, the system analyzes weaponized binaries, scripts, and high-compression documents in complete host isolation, destroying physical files immediately following memory feature extraction.")

    add_header(doc, "10.2 Academic and Practical Learnings", level=2)
    add_para(doc, "Key academic and practical milestones achieved during this project include:")
    add_bullet(doc, "Deepened operational comprehension of byte distributions, Claude Shannon's entropy equations, and Portable Executable (PE) header specifications.", "Binary & Information Theory:")
    add_bullet(doc, "Mastered ensemble bagging, hyperparameter optimization via GridSearchCV, probability calibration, and resolving false positive classification anomalies.", "Applied Machine Learning:")
    add_bullet(doc, "Applied NLTK tokenization and Type-Token Ratio (TTR) algorithms to mine semantic features from unformatted binary byte streams.", "Natural Language Processing:")
    add_bullet(doc, "Constructed production-grade Flask architectures with session protection, scrypt password hashing, REST APIs, and normalized relational database schemas.", "Full-Stack Security Engineering:")

    # ==========================================
    # 11. FUTURE ENHANCEMENTS
    # ==========================================
    add_header(doc, "11. FUTURE ENHANCEMENTS", level=1)

    add_header(doc, "11.1 Dynamic Sandboxing & Hybrid Analysis", level=2)
    add_para(doc, "The platform's detection envelope can be extended by integrating a secondary, asynchronous Dynamic Analysis Sandbox (such as Cuckoo Sandbox or Docker micro-containers). When a file receives a 'SUSPICIOUS' static verdict, the system could automatically dispatch the payload to a locked virtual machine to record live process mutations and network beacons, synthesizing both static and dynamic scores into a unified Threat Index.")

    add_header(doc, "11.2 Deep Learning & Byte-Level Neural Networks (MalConv)", level=2)
    add_para(doc, "Future iterations can implement deep learning architectures such as MalConv (Convolutional Neural Networks operating on raw byte streams) or Bidirectional Long Short-Term Memory (BiLSTM) networks. Deep neural networks automatically learn complex spatial feature hierarchies across binary bytes, minimizing the necessity for handcrafted feature engineering.")

    add_header(doc, "11.3 YARA Signature Rule Matching Engine", level=2)
    add_para(doc, "Integrating the open-source YARA pattern-matching engine into feature_extractor.py would enable the application to cross-reference extracted strings against known advanced persistent threat (APT) rules, combining heuristic machine learning with established threat intelligence.")

    add_header(doc, "11.4 Cloud Microservices & Enterprise SIEM Integration", level=2)
    add_para(doc, "Packaging the application within Docker containers orchestrated via Kubernetes would enable seamless horizontal scaling across enterprise ingress nodes. Exposing authenticated REST APIs would allow security operations teams to integrate the file scanner directly into email gateways (e.g. Postfix), cloud storage pipelines (AWS S3, Google Drive), and Security Information and Event Management (SIEM) platforms (Splunk, Elastic SIEM) for automated enterprise threat monitoring.")

    # Save Document
    output_filename = "AI_Malicious_File_Detection_Project_Report.docx"
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), output_filename)
    doc.save(output_path)
    print(f"Report generated successfully at: {output_path}")

if __name__ == "__main__":
    generate_report()
