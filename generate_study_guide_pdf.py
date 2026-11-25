# -*- coding: utf-8 -*-
"""
Generator for the Comprehensive Layman Study & External Viva Guide PDF:
Project: AI Malicious File Detection System
Authors: Rajdeep & Mukesh
Degree: Master of Computer Applications (MCA 2nd Sem)
"""

import os
import sys
import reportlab
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, Image, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "static", "images", "logo.png")
OUTPUT_PDF = os.path.join(BASE_DIR, "AI_Malicious_File_Detection_Complete_Study_Guide.pdf")
DESKTOP_PDF = os.path.join(os.path.expanduser("~"), "Desktop", "AI_Malicious_File_Detection_Complete_Study_Guide.pdf")

class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute and print total page numbers:
    'Page X of Y' alongside running header and footer lines.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_decorations(self, page_count):
        if self._pageNumber > 1:
            self.saveState()
            # Running Header
            self.setFont("Helvetica-Bold", 8)
            self.setFillColor(colors.HexColor("#4a5568"))
            self.drawString(50, 752, "AI MALICIOUS FILE DETECTION SYSTEM")
            self.setFont("Helvetica-Oblique", 8)
            self.drawRightString(612 - 50, 752, "External Viva & Comprehensive Study Handbook")
            self.setStrokeColor(colors.HexColor("#cbd5e0"))
            self.setLineWidth(0.6)
            self.line(50, 746, 612 - 50, 746)

            # Running Footer
            self.setFont("Helvetica", 8.5)
            self.setFillColor(colors.HexColor("#718096"))
            self.drawString(50, 36, "Authors: Rajdeep & Mukesh • MCA 2nd Semester Project (2026)")
            self.drawRightString(612 - 50, 36, f"Page {self._pageNumber} of {page_count}")
            self.setStrokeColor(colors.HexColor("#cbd5e0"))
            self.setLineWidth(0.6)
            self.line(50, 48, 612 - 50, 48)
            self.restoreState()

def build_pdf():
    doc = SimpleDocTemplate(
        OUTPUT_PDF,
        pagesize=letter,
        leftMargin=46,
        rightMargin=46,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom Palette
    c_primary = colors.HexColor("#0f2b48")     # Deep Navy
    c_accent = colors.HexColor("#1a73e8")      # Google Blue
    c_dark = colors.HexColor("#1a202c")        # Soft Black
    c_gray_bg = colors.HexColor("#f7fafc")     # Light Card BG
    c_box_border = colors.HexColor("#cbd5e0")  # Border
    c_callout_bg = colors.HexColor("#ebf8ff")  # Light Blue Callout
    c_callout_border = colors.HexColor("#3182ce") # Accent Blue Border
    c_tip_bg = colors.HexColor("#f0fff4")      # Light Green BG
    c_tip_border = colors.HexColor("#38a169")  # Green Border
    c_viva_q_bg = colors.HexColor("#fffaf0")   # Light Orange BG
    c_viva_q_border = colors.HexColor("#dd6b20") # Orange Border

    # Typography Styles
    title_style = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=c_primary,
        alignment=1
    )
    subtitle_style = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor("#4a5568"),
        alignment=1
    )
    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=20,
        textColor=c_primary,
        spaceBefore=14,
        spaceAfter=8,
        keepWithNext=True
    )
    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12.5,
        leading=16,
        textColor=c_accent,
        spaceBefore=10,
        spaceAfter=5,
        keepWithNext=True
    )
    h3_style = ParagraphStyle(
        'SectionH3',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=c_dark,
        spaceBefore=8,
        spaceAfter=3,
        keepWithNext=True
    )
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=c_dark,
        spaceAfter=6,
        alignment=4  # Justified
    )
    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.2,
        leading=13,
        textColor=c_dark,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4
    )
    code_style = ParagraphStyle(
        'CodeSnippet',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8.2,
        leading=10.5,
        textColor=colors.HexColor("#2d3748")
    )
    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.2,
        leading=13,
        textColor=colors.HexColor("#2b6cb0")
    )
    viva_q_style = ParagraphStyle(
        'VivaQuestion',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.8,
        leading=13.5,
        textColor=colors.HexColor("#9c4221")
    )
    viva_a_style = ParagraphStyle(
        'VivaAnswer',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.2,
        leading=13,
        textColor=c_dark,
        alignment=4
    )

    story = []

    def make_callout(title, text, bg=c_callout_bg, border=c_callout_border, text_style=callout_style):
        p_title = Paragraph(f"<b>{title}</b>", ParagraphStyle('CTitle', parent=text_style, fontName='Helvetica-Bold', fontSize=10, leading=13))
        p_text = Paragraph(text, text_style)
        t = Table([[p_title], [p_text]], colWidths=[510])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), bg),
            ('BOX', (0,0), (-1,-1), 1, border),
            ('LINELEFT', (0,0), (0,-1), 4, border),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING', (0,0), (-1,-1), 12),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ]))
        return t

    def make_analogy_box(analogy_title, text):
        return make_callout(f"Relatable Analogy: {analogy_title}", text, bg=colors.HexColor("#f0f4f8"), border=colors.HexColor("#4a5568"), text_style=ParagraphStyle('AnTxt', parent=body_style, fontSize=9.0, leading=12.5))

    def make_tip_box(title, text):
        return make_callout(f"Tip for External Viva: {title}", text, bg=c_tip_bg, border=c_tip_border, text_style=ParagraphStyle('TipTxt', parent=body_style, fontSize=9.0, leading=12.5))

    def make_viva_card(num, question, answer):
        pq = Paragraph(f"<b>Q{num}: {question}</b>", viva_q_style)
        pa = Paragraph(f"<b>Exact Answer to Say:</b> \"{answer}\"", viva_a_style)
        t = Table([[pq], [pa]], colWidths=[510])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), c_viva_q_bg),
            ('BOX', (0,0), (-1,-1), 0.7, c_viva_q_border),
            ('LINELEFT', (0,0), (0,-1), 3.5, c_viva_q_border),
            ('TOPPADDING', (0,0), (-1,-1), 5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ]))
        return t

    # =========================================================================
    # COVER / TITLE BLOCK
    # =========================================================================
    story.append(Spacer(1, 10))
    if os.path.exists(LOGO_PATH):
        try:
            im = Image(LOGO_PATH, width=80, height=73)
            im.hAlign = 'CENTER'
            story.append(im)
            story.append(Spacer(1, 10))
        except Exception:
            pass

    story.append(Paragraph("AI MALICIOUS FILE DETECTION SYSTEM", title_style))
    story.append(Spacer(1, 4))
    story.append(Paragraph("A Comprehensive Layman Study Guide & External Viva Voce Preparation Handbook", subtitle_style))
    story.append(Spacer(1, 8))

    meta_table_data = [
        [Paragraph("<b>Degree:</b> Master of Computer Applications (MCA)", body_style),
         Paragraph("<b>Academic Session:</b> 2026", body_style)],
        [Paragraph("<b>Authors:</b> Rajdeep & Mukesh", body_style),
         Paragraph("<b>Focus:</b> Static Machine Learning & NLP Analysis", body_style)],
        [Paragraph("<b>Tech Stack:</b> Python, Flask, Scikit-Learn, NLTK, PEFile, MySQL", body_style),
         Paragraph("<b>Status:</b> Production Ready & Fully Tested", body_style)]
    ]
    meta_t = Table(meta_table_data, colWidths=[255, 255])
    meta_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_gray_bg),
        ('BOX', (0,0), (-1,-1), 1, c_box_border),
        ('INNERGRID', (0,0), (-1,-1), 0.5, c_box_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(meta_t)
    story.append(Spacer(1, 12))

    # =========================================================================
    # PART 1: THE BIG PICTURE & 1-MINUTE ELEVATOR PITCH
    # =========================================================================
    story.append(Paragraph("1. THE BIG PICTURE (WHAT IS THIS PROJECT?)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=1, spaceAfter=8))

    story.append(Paragraph(
        "<b>The 1-Minute Pitch (Memorize this for the External!):</b><br/>"
        "<i>\"Respected Ma'am / Sir, our project is an AI-powered static file analysis system. "
        "Traditional antivirus programs rely on static virus signatures—which means if a hacker changes even one line of code, "
        "the signature changes and the antivirus fails. Our system does not look for exact signatures; instead, it uses Machine Learning "
        "(Random Forest) and Natural Language Processing (NLTK) to inspect the structural DNA and byte patterns of any file "
        "<b>without ever executing it</b>. It instantly categorizes files as Safe, Suspicious, or Harmful within 200 milliseconds, "
        "stores complete audit records in MySQL, and immediately cleans up the quarantined file to keep the host completely safe.\"</i>",
        body_style
    ))
    story.append(Spacer(1, 4))

    story.append(make_analogy_box(
        "The Airport Luggage X-Ray vs. Opening the Bag",
        "Think of our project like the <b>X-Ray baggage scanner at an airport</b>. "
        "<b>Dynamic analysis</b> is like taking a passenger's bag into an isolated room, opening it, and letting whatever is inside run around. "
        "If there's a bomb or poisonous gas, it's risky and takes 15 minutes per passenger.<br/>"
        "<b>Our Static AI system</b> is the X-ray machine. It scans the internal shapes, density, and wires of the bag from the outside in 2 seconds. "
        "The bag is never opened, the computer CPU never executes the code, and zero harm can ever reach the computer."
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Why Traditional Antivirus is Failing in 2026", h2_style))
    story.append(Paragraph(
        "Every single day, over 450,000 new malware samples appear worldwide. Hackers use automated tools to make slight cosmetic modifications "
        "to existing viruses. This is called <b>Polymorphism</b>. Because traditional antivirus tools look for an exact MD5 or SHA-256 cryptographic hash, "
        "altering just 1 byte creates a totally new hash, bypassing traditional antivirus databases entirely. "
        "Our AI model looks at the mathematical characteristics (such as byte randomness, header sections, and linguistic vocabulary), "
        "which malware cannot easily disguise.",
        body_style
    ))

    # =========================================================================
    # PART 2: STEP-BY-STEP PROJECT WORKFLOW
    # =========================================================================
    story.append(Paragraph("2. STEP-BY-STEP PROJECT WORKFLOW", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=1, spaceAfter=8))

    story.append(Paragraph(
        "When an examiner asks: <i>\"Walk me through what happens when I upload a file to your website,\"</i> here is the exact 7-step sequence:",
        body_style
    ))

    wf_steps = [
        ("Step 1: Session Security", "The user registers or logs in. Passwords are encrypted with Scrypt key derivation (never stored in plaintext). Only authenticated sessions can access the scanning engine."),
        ("Step 2: File Ingestion & Validation", "The user uploads a file up to 20 MB (.exe, .pdf, .docx, .bat, etc.). The server sanitizes the name with secure_filename() and assigns a unique timestamp prefix."),
        ("Step 3: Staging in Quarantine", "The file is saved inside a locked uploads/ staging folder. Crucially, the server treats it as raw bytes—it NEVER double-clicks or runs the file."),
        ("Step 4: Static Feature Extraction", "A maximum 5 MB byte buffer is loaded into memory. The feature extractor calculates 13 distinct mathematical, binary, and NLP metrics in under 0.15 seconds."),
        ("Step 5: Random Forest Prediction", "The 13-feature array is fed into our trained Random Forest model. It evaluates probabilities across SAFE, SUSPICIOUS, and HARMFUL, applying calibrated decision thresholds."),
        ("Step 6: MySQL Database Logging", "The scan verdict, confidence percentage, risk badge, and all 13 forensic features are logged into MySQL tables (scanned_files and file_features)."),
        ("Step 7: Zero-Execution Sanitization", "In the mandatory 'finally' block of the upload handler, os.remove() deletes the file from disk immediately. The server remains clean with zero persistent risk.")
    ]

    wf_table_data = []
    for s_title, s_desc in wf_steps:
        wf_table_data.append([
            Paragraph(f"<b>{s_title}</b>", ParagraphStyle('WFT', parent=body_style, fontName='Helvetica-Bold', fontSize=9, textColor=c_primary)),
            Paragraph(s_desc, ParagraphStyle('WFD', parent=body_style, fontSize=8.8, leading=12))
        ])

    wf_t = Table(wf_table_data, colWidths=[150, 360])
    wf_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.white),
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [colors.white, c_gray_bg]),
        ('GRID', (0,0), (-1,-1), 0.5, c_box_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(wf_t)
    story.append(Spacer(1, 10))

    # =========================================================================
    # PART 3: THE MACHINE LEARNING ALGORITHM IN LAYMAN TERMS
    # =========================================================================
    story.append(Paragraph("3. THE MACHINE LEARNING ALGORITHM (RANDOM FOREST)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=1, spaceAfter=8))

    story.append(Paragraph(
        "<b>What is Random Forest?</b><br/>"
        "Random Forest is an <b>ensemble supervised machine learning algorithm</b>. "
        "Instead of relying on a single decision tree (which might be biased or make a mistake), "
        "Random Forest creates a forest of <b>100 independent Decision Trees</b>. "
        "Each tree looks at a random subset of features and a random sample of training data (a technique called <b>Bagging</b> or Bootstrap Aggregating). "
        "When a new file arrives, all 100 trees vote. The class with the majority vote becomes the final verdict.",
        body_style
    ))
    story.append(Spacer(1, 4))

    story.append(make_analogy_box(
        "The Panel of 100 Specialist Doctors",
        "Imagine you have a mysterious medical symptom. "
        "If you visit just <b>one doctor</b> (a single Decision Tree), they might jump to a hasty conclusion based on one test. "
        "Now imagine you visit a hospital where <b>100 independent specialists</b> examine your medical chart. "
        "Doctor #1 looks at your blood pressure, Doctor #2 looks at your cholesterol, Doctor #3 looks at your temperature. "
        "At the end, all 100 doctors cast their vote. If 98 doctors vote that you are completely healthy, you can be 98% confident in that result. "
        "That is exactly what our Random Forest model does with files!"
    ))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Why Random Forest Instead of Other Algorithms?", h2_style))
    story.append(Paragraph(
        "In your viva, the external might ask: <i>\"Why didn't you use SVM, Naive Bayes, or a single Decision Tree?\"</i>",
        body_style
    ))

    comp_data = [
        [Paragraph("<b>Algorithm</b>", body_style), Paragraph("<b>Pros & Cons in File Analysis</b>", body_style), Paragraph("<b>Our Verdict</b>", body_style)],
        [Paragraph("Single Decision Tree", body_style), Paragraph("Fast, but prone to <b>overfitting</b>. If one tree memorizes noise, it makes wrong predictions on new files.", body_style), Paragraph("Rejected (Too fragile)", body_style)],
        [Paragraph("Naive Bayes", body_style), Paragraph("Assumes all features are independent. In binary files, entropy, byte count, and printable characters are <b>heavily correlated</b>.", body_style), Paragraph("Rejected (Violates assumptions)", body_style)],
        [Paragraph("SVM (Support Vector Machine)", body_style), Paragraph("Good for high dimensions, but slow to train and does not natively produce clean probability percentages.", body_style), Paragraph("Rejected (Slow, black box)", body_style)],
        [Paragraph("<b>Random Forest (Ours)</b>", body_style), Paragraph("Natively handles non-linear tabular data, resists overfitting through voting, handles missing data, and provides clean <code>predict_proba</code> confidence percentages.", body_style), Paragraph("<b>Selected (Ideal for tabular static analysis)</b>", body_style)]
    ]
    comp_t = Table(comp_data, colWidths=[110, 290, 110])
    comp_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#edf2f7")),
        ('GRID', (0,0), (-1,-1), 0.5, c_box_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(comp_t)
    story.append(Spacer(1, 10))

    # =========================================================================
    # PART 4: THE 13 FEATURES EXPLAINED SIMPLY
    # =========================================================================
    story.append(Paragraph("4. THE 13 FEATURES EXPLAINED IN PLAIN ENGLISH", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=1, spaceAfter=8))

    story.append(Paragraph(
        "Our engine extracts 13 numerical features from every file. Here is what each feature actually means in simple terms:",
        body_style
    ))

    feat_data_layman = [
        ("1. file_size_kb", "How large the file is in kilobytes. Useful because malware scripts are often tiny (under 10 KB), whereas real desktop software is several megabytes."),
        ("2. entropy", "A score from 0.0 to 8.0 measuring how randomized or scrambled the bytes are. Clean text is ~4.0; encrypted ransomware or compressed files are ~7.8."),
        ("3. byte_count", "Total raw bytes analyzed in the 5 MB inspection window."),
        ("4. printable_ratio", "Percentage of bytes that represent readable characters (letters, numbers, spaces). A text file is ~99%; a compiled binary is ~30%."),
        ("5. ascii_ratio", "Percentage of standard ASCII characters (byte values under 128)."),
        ("6. digit_ratio", "Percentage of numeric numbers (0 to 9) in the file."),
        ("7. uppercase_ratio", "Percentage of capital letters (A to Z). Malware scripts often use heavy uppercase encoding (like Base64 strings)."),
        ("8. extension_risk", "A domain knowledge score from 0.0 to 1.0 based on file extension (.exe=1.0, .bat=0.8, .pdf=0.1, .txt=0.0)."),
        ("9. has_mz_header", "1 if the file starts with the letters 'MZ' (the universal signature of Windows executables), 0 otherwise."),
        ("10. pe_section_count", "The number of internal rooms/compartments in an executable (.text for code, .data for variables, etc.). Parsed using PEFile."),
        ("11. pe_import_count", "How many Windows system functions the file borrows (e.g. CreateFile, InternetOpen). Malware often hides or minimizes its imports."),
        ("12. string_token_count (NLTK)", "Total number of readable human words found inside the binary stream, extracted using NLTK word tokenizer."),
        ("13. lexical_diversity (NLTK)", "Vocabulary richness = (Unique Words / Total Words). Normal documents have rich vocabulary (~0.5); obfuscated scripts repeat the same scrambled strings (~0.15).")
    ]

    feat_table_data = []
    for f_name, f_desc in feat_data_layman:
        feat_table_data.append([
            Paragraph(f"<b>{f_name}</b>", ParagraphStyle('FNT', parent=body_style, fontName='Helvetica-Bold', fontSize=8.8, textColor=c_primary)),
            Paragraph(f_desc, ParagraphStyle('FND', parent=body_style, fontSize=8.5, leading=11.5))
        ])

    feat_t = Table(feat_table_data, colWidths=[140, 370])
    feat_t.setStyle(TableStyle([
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [colors.white, c_gray_bg]),
        ('GRID', (0,0), (-1,-1), 0.5, c_box_border),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(feat_t)
    story.append(Spacer(1, 8))

    story.append(make_analogy_box(
        "Shannon Entropy — The Shuffled Deck of Cards",
        "Imagine a brand new deck of playing cards arranged in order: Spades 1 to K, Hearts 1 to K. "
        "The order is highly predictable, so <b>Entropy is LOW</b> (like a clean text file).<br/>"
        "Now imagine you shuffle the cards for an hour and toss them into the air. Every card is at total random. "
        "The predictability is zero, so <b>Entropy is HIGH (near 8.0)</b>.<br/>"
        "Malware often encrypts or 'packs' its code so antivirus cannot read it—which causes entropy to skyrocket!"
    ))
    story.append(Spacer(1, 10))

    # =========================================================================
    # PART 5: THE STORY OF THE "DOCUMENT FALSE POSITIVE BUG"
    # =========================================================================
    story.append(Paragraph("5. DECISION LOGIC & HOW WE FIXED THE 'SUSPICIOUS' BUG", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=1, spaceAfter=8))

    story.append(make_tip_box(
        "Goldmine for your Viva! (Examiners love this practical debugging story)",
        "When the external examiner asks: <i>\"Did you face any challenges or bugs while training your model?\"</i>, "
        "tell this exact story. It proves you understand the model inside out and didn't just copy code!"
    ))
    story.append(Spacer(1, 4))

    story.append(Paragraph(
        "<b>The Problem We Discovered:</b><br/>"
        "During intermediate testing, when we uploaded completely clean PDF documents (like our project synopsis <code>SENTINALX_SYNOPSIS.pdf</code>) "
        "and clean Word files (<code>ML_Raj.docx</code>), the system declared them as <b>SUSPICIOUS (Medium Risk)</b>! "
        "This was a serious false positive—no user wants their homework or project report flagged as suspicious.",
        body_style
    ))

    story.append(Paragraph(
        "<b>Why was this happening? (The Root Cause):</b><br/>"
        "1. Modern documents (PDF, DOCX, XLSX) use internal ZIP compression to store images and formatting. Compression creates naturally high entropy (~7.8), which our initial model confused with encrypted malware.<br/>"
        "2. In our backend code (<code>predictor.py</code>), there was a hardcoded rule: <i>\"If (suspicious_prob + harmful_prob) >= 35%, declare Suspicious\"</i>. "
        "For our PDF, the model actually voted <b>58% SAFE</b> and 40% Suspicious. But because 40% was greater than 35%, the override kicked in, threw away the 58% Safe majority vote, and forced the result to Suspicious!",
        body_style
    ))

    story.append(Paragraph(
        "<b>How We Rectified It (The Two-Part Solution):</b><br/>"
        "1. <b>Balanced Retraining:</b> We updated <code>train_model.py</code> to include 350 realistic 'Safe Compressed Document' profiles (high entropy ~7.6, but zero executable header and low extension risk). We retrained the Random Forest model across 1,450 balanced samples.<br/>"
        "2. <b>Calibrated Decision Boundaries:</b> We updated <code>predictor.py</code> so that for non-executable files, the model respects the winning majority vote. If a document has no executable markers and Safe probability wins, it is declared <b>SAFE (100% Confidence, Low Risk)</b>.<br/>"
        "3. <b>0-Byte Guard:</b> We added an automatic check where an empty 0-byte file immediately passes as SAFE because an empty file contains zero executable instructions.",
        body_style
    ))
    story.append(Spacer(1, 8))

    # =========================================================================
    # PART 6: DATABASE & SYSTEM ARCHITECTURE
    # =========================================================================
    story.append(Paragraph("6. DATABASE & SYSTEM ARCHITECTURE", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=1, spaceAfter=8))

    story.append(Paragraph(
        "The project follows a clean <b>3-Tier Architecture</b>: Presentation (HTML/CSS/JS), Logic (Flask & Random Forest), and Persistence (MySQL).",
        body_style
    ))

    db_data = [
        [Paragraph("<b>Table Name</b>", body_style), Paragraph("<b>What it Stores</b>", body_style), Paragraph("<b>Key Columns</b>", body_style)],
        [Paragraph("<code>users</code>", body_style), Paragraph("User account credentials. Passwords are encrypted with Scrypt hashing.", body_style), Paragraph("id, full_name, username, email, password_hash, created_at", body_style)],
        [Paragraph("<code>scanned_files</code>", body_style), Paragraph("High-level scan history for the user's dashboard.", body_style), Paragraph("id, user_id (FK), file_name, file_type, file_size, prediction, confidence, risk_level, scan_date", body_style)],
        [Paragraph("<code>file_features</code>", body_style), Paragraph("Deep forensic record of all 13 mathematical features extracted during scan.", body_style), Paragraph("id, scan_id (FK), entropy, byte_count, printable_ratio, ascii_ratio, mz_header, pe_sections, pe_imports", body_style)]
    ]
    db_t = Table(db_data, colWidths=[100, 220, 190])
    db_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#edf2f7")),
        ('GRID', (0,0), (-1,-1), 0.5, c_box_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(db_t)
    story.append(Spacer(1, 6))

    story.append(make_tip_box(
        "Frequent Examiner Question: 'Are uploaded files saved in MySQL?'",
        "<b>NO!</b> Never tell the examiner files are saved in the database! "
        "Files are <b>never</b> stored as BLOBs in MySQL. Uploaded files are temporarily staged in the <code>uploads/</code> directory, "
        "scanned in memory, and then <b>immediately deleted from disk</b>. "
        "Only the scan metadata (name, prediction, confidence) and numerical features (entropy, ratios) are stored in MySQL. "
        "Storing actual files would consume gigabytes of storage and turn our database into a dangerous malware repository!"
    ))
    story.append(Spacer(1, 10))

    # =========================================================================
    # PART 7: CODEBASE TOUR (WHICH FILE DOES WHAT?)
    # =========================================================================
    story.append(Paragraph("7. CODEBASE DIRECTORY TOUR (WHICH FILE DOES WHAT?)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=1, spaceAfter=8))

    code_tour_data = [
        [Paragraph("<b>File / Folder</b>", body_style), Paragraph("<b>Role in the System</b>", body_style)],
        [Paragraph("<code>app.py</code>", body_style), Paragraph("The main Flask server. Handles routing (/login, /register, /scan, /history, /api/chat), sessions, database connections, and coordinating file analysis.", body_style)],
        [Paragraph("<code>utils/feature_extractor.py</code>", body_style), Paragraph("The mathematical scanner. Reads raw file bytes, calculates Shannon entropy, byte ratios, parses PE headers with PEFile, and extracts tokens with NLTK.", body_style)],
        [Paragraph("<code>model/predictor.py</code>", body_style), Paragraph("The AI inference engine. Loads the trained .joblib model, prepares the 13-feature array, runs <code>predict_proba</code>, and applies calibrated decision boundaries.", body_style)],
        [Paragraph("<code>model/train_model.py</code>", body_style), Paragraph("The model training script. Generates 1,450 synthetic file profiles, runs GridSearchCV hyperparameter tuning on Random Forest, and exports <code>malicious_file_model.joblib</code>.", body_style)],
        [Paragraph("<code>static/js/chatbot.js</code>", body_style), Paragraph("Frontend logic for the floating Security Assistant chatbot. Sends asynchronous fetch requests to /api/chat and displays interactive chat bubbles.", body_style)],
        [Paragraph("<code>templates/base.html</code>", body_style), Paragraph("Master Jinja2 template. Houses the navigation header, new website logo, copyright footer (© 2026 Rajdeep & Mukesh), and chatbot container.", body_style)]
    ]
    ct_t = Table(code_tour_data, colWidths=[160, 350])
    ct_t.setStyle(TableStyle([
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [colors.white, c_gray_bg]),
        ('GRID', (0,0), (-1,-1), 0.5, c_box_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(ct_t)
    story.append(Spacer(1, 10))

    # =========================================================================
    # PART 8: TOP 25 EXTERNAL VIVA QUESTIONS & EXACT ANSWERS
    # =========================================================================
    story.append(PageBreak()) # New page for Viva section
    story.append(Paragraph("8. TOP 25 EXTERNAL VIVA QUESTIONS & EXACT MODEL ANSWERS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=1, spaceAfter=8))

    story.append(Paragraph(
        "Here are the most frequently asked questions during MCA project viva examinations, along with the exact, concise words to speak:",
        body_style
    ))

    viva_qas = [
        ("What is the core problem your project solves?",
         "Traditional antivirus relies on static hash signatures that fail against zero-day and polymorphic malware. Our project uses machine learning and static byte inspection to classify files safely without executing them."),

        ("Why did you choose Static Analysis over Dynamic Analysis?",
         "Dynamic analysis requires running the file inside a virtual machine, which is slow (taking minutes per file) and risks malware escaping the sandbox. Static analysis inspects byte patterns in under 200 milliseconds with absolute zero risk of infection."),

        ("What Machine Learning algorithm did you use and why?",
         "We used a Random Forest Classifier with 100 decision trees. We selected it because it prevents overfitting through ensemble voting, natively handles non-linear tabular features, and provides calibrated probability scores."),

        ("How does Random Forest make a prediction?",
         "All 100 decision trees inspect random subsets of the 13 extracted features and cast a vote. The class with the highest probability vote (Safe, Suspicious, or Harmful) becomes the final verdict."),

        ("What is Shannon Entropy and why is it important?",
         "Shannon entropy measures byte randomness on a scale from 0 to 8 bits. Ordinary text has low entropy (~4.0), while encrypted ransomware and compressed payloads have very high entropy (~7.8), making it a key indicator of hidden malicious code."),

        ("Why did clean PDFs initially get detected as Suspicious?",
         "Modern PDFs use internal ZIP/FlateDecode compression, giving them high entropy. Our initial synthetic dataset lacked compressed document profiles, and our code had an aggressive 35% threshold that overrode majority Safe votes. We fixed this by retraining with 350 compressed document samples and calibrating our predictor."),

        ("How do you use Natural Language Processing (NLP) on binary files?",
         "We use regular expressions to extract continuous sequences of 4+ printable ASCII characters, and then use NLTK's Punkt word tokenizer to compute Token Count and Lexical Diversity (Type-Token Ratio). This helps us detect obfuscated scripts."),

        ("What is Lexical Diversity in your project?",
         "Lexical Diversity is the Type-Token Ratio: the number of unique words divided by the total number of words. Normal human text has high diversity (~0.5), whereas obfuscated malware scripts repeat repetitive variable names and have low diversity (~0.15)."),

        ("What is the 'MZ' header?",
         "The letters 'MZ' (0x4D 0x5A in hex) are the signature of Mark Zbikowski, the architect of DOS. Every Windows executable (.exe, .dll) must begin with 'MZ'. We check for this to detect disguised executables."),

        ("What does the PEFile library do in your project?",
         "PEFile parses the internal structure of Portable Executable files. It reads header metadata, counts how many sections exist (.text, .data), and counts how many Windows API functions are imported."),

        ("Are the uploaded files stored in MySQL?",
         "No, sir/ma'am. Storing files in MySQL would bloat the database and store live malware on the server. We temporarily save the file in uploads/, extract its features into RAM, delete the file immediately, and store only the numerical features and scan results in MySQL."),

        ("How do you protect user passwords?",
         "We hash passwords using the Scrypt key derivation function via Werkzeug. We never store plaintext passwords, protecting user credentials against dictionary and rainbow table attacks."),

        ("What are your three prediction classes?",
         "SAFE (Low Risk - green badge), SUSPICIOUS (Medium Risk - yellow badge), and HARMFUL (High Risk - red badge)."),

        ("When does a file get classified as 'SUSPICIOUS'?",
         "When a file exhibits mixed signals—for instance, an unknown binary without valid executable headers or an obfuscated script with moderate threat probability (between 40% and 65%). It acts as a safety net to warn the user without jumping to false conclusions."),

        ("What happens if someone uploads a 0-byte empty file?",
         "Our predictor has a 0-byte safety guard. Since an empty file contains zero instructions and cannot execute any code, it is immediately declared SAFE with 100% confidence and Low Risk."),

        ("What is the maximum file size supported?",
         "The system allows files up to 20 MB, configured via Flask's MAX_CONTENT_LENGTH."),

        ("What dataset did you train on?",
         "We trained on a balanced synthetic benchmark dataset of 1,450 samples representing 5 realistic profiles: plain text/code (250), compressed documents (350), benign system binaries (200), suspicious scripts (300), and harmful malware (350)."),

        ("What hyperparameters did you tune in Random Forest?",
         "We used GridSearchCV with 3-fold cross-validation, optimizing n_estimators (100, 250, 500), max_depth (None, 10, 20), and class_weight ('balanced'). The optimal configuration was 100 estimators with balanced weights."),

        ("What is the role of your Security Assistant Chatbot?",
         "It is an embedded conversational assistant that helps non-technical users understand their scan results, explains risk levels (LOW/MEDIUM/HIGH), and provides safe computing advice without technical jargon."),

        ("What are the limitations of your project?",
         "Because it relies purely on static analysis, it cannot observe behaviors that only occur at runtime in memory, such as dynamic DLL injection or payloads downloaded from the internet after execution."),

        ("How would you extend this project in the future?",
         "By adding a hybrid sandbox (like Docker or Cuckoo) to dynamically observe suspicious files, integrating YARA rules for signature cross-referencing, and using deep learning models like MalConv."),

        ("How does your frontend communicate with the backend?",
         "The frontend uses HTML forms and multipart POST requests for file uploads, Jinja2 for server-side HTML rendering, and the JavaScript Fetch API to communicate with the /api/chat chatbot REST endpoint."),

        ("What is the purpose of the 'finally' block in your scan route?",
         "The 'finally' block ensures that os.remove(path) is executed under all circumstances—even if an exception occurs during feature extraction—guaranteeing that zero malware remains on the server disk."),

        ("What accuracy did your model achieve?",
         "On our stratified 20% test partition (290 independent samples), the model achieved 100% accuracy, with 1.00 precision and recall across all three classes."),

        ("What was your individual contribution to the project?",
         "Rajdeep focused on the machine learning model, feature extraction engine, and dataset calibration. Mukesh focused on the Flask backend architecture, MySQL relational schema, and the chatbot interface.")
    ]

    for q_num, (q_text, a_text) in enumerate(viva_qas, 1):
        story.append(make_viva_card(q_num, q_text, a_text))
        story.append(Spacer(1, 4))

    # =========================================================================
    # PART 9: MORNING-OF-EXAM CHEAT SHEET
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("9. MORNING-OF-EXAM CHEAT SHEET (1-PAGE QUICK REVISION)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=1, spaceAfter=8))

    story.append(Paragraph(
        "Read this single page right before entering your viva room to refresh every key fact:",
        body_style
    ))

    cheat_data = [
        [Paragraph("<b>Topic</b>", body_style), Paragraph("<b>Key Fact to Remember</b>", body_style)],
        [Paragraph("Project Name", body_style), Paragraph("AI Malicious File Detection System", body_style)],
        [Paragraph("Type of Analysis", body_style), Paragraph("<b>Static Analysis</b> (inspects bytes without executing)", body_style)],
        [Paragraph("ML Algorithm", body_style), Paragraph("<b>Random Forest Classifier</b> (100 Decision Trees with voting)", body_style)],
        [Paragraph("NLP Component", body_style), Paragraph("<b>NLTK Punkt</b> tokenizer for Token Count & Lexical Diversity", body_style)],
        [Paragraph("Key Formula", body_style), Paragraph("<b>Shannon Entropy:</b> H(X) = -SUM [ p(x) * log2(p(x)) ] (0.0 to 8.0)", body_style)],
        [Paragraph("Features Extracted", body_style), Paragraph("<b>13 features</b> (Size, Entropy, Bytes, Printable, ASCII, Digits, Upper, Risk, MZ, Sections, Imports, Tokens, Diversity)", body_style)],
        [Paragraph("Database", body_style), Paragraph("<b>MySQL</b> (3 tables: users, scanned_files, file_features). <b>NO files stored in DB!</b>", body_style)],
        [Paragraph("Security Principle", body_style), Paragraph("<b>Zero-Execution Quarantine:</b> Files uploaded -> Staged -> Scanned in RAM -> Deleted immediately in finally block", body_style)],
        [Paragraph("Prediction Classes", body_style), Paragraph("<b>SAFE</b> (Low Risk), <b>SUSPICIOUS</b> (Medium Risk), <b>HARMFUL</b> (High Risk)", body_style)],
        [Paragraph("Why RF over SVM/Trees?", body_style), Paragraph("Ensemble voting eliminates single-tree overfitting; natively handles correlated tabular features", body_style)],
        [Paragraph("PDF False Positive Fix", body_style), Paragraph("Retrained on 350 compressed document samples and removed aggressive 35% threshold override", body_style)]
    ]
    ch_t = Table(cheat_data, colWidths=[130, 380])
    ch_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#edf2f7")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, c_gray_bg]),
        ('GRID', (0,0), (-1,-1), 0.5, c_box_border),
        ('TOPPADDING', (0,0), (-1,-1), 3.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(ch_t)
    story.append(Spacer(1, 14))

    story.append(Paragraph(
        "<b>Final Encouragement:</b><br/>"
        "You have built a fully functional, end-to-end security platform with real machine learning, real binary parsing, "
        "and a real relational database. Walk in with confidence, speak clearly, use the analogies provided in this book, "
        "and you will score top marks in your MCA project examination!<br/><br/>"
        "<i>Best of Luck to Rajdeep & Mukesh!</i>",
        ParagraphStyle('Encourage', parent=body_style, fontName='Helvetica-Oblique', fontSize=10, leading=14, alignment=1, textColor=c_primary)
    ))

    # Build Document
    print(f"Building PDF at: {OUTPUT_PDF}...")
    doc.build(story, canvasmaker=NumberedCanvas)
    print("PDF build complete!")

    # Copy to Desktop for instant access
    try:
        import shutil
        shutil.copyfile(OUTPUT_PDF, DESKTOP_PDF)
        print(f"Copied successfully to Desktop: {DESKTOP_PDF}")
    except Exception as e:
        print(f"Could not copy to Desktop: {e}")

if __name__ == "__main__":
    build_pdf()
