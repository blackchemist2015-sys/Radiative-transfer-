"""
Build the Word versions of the RT1-RT4 question bank.

    python3 scripts/make_qb_docx.py

Reads  courses/radiative-transfer/QB_RT1-RT4_question_bank.md
Writes RT1-RT4_Question_Bank.docx          teacher copy: each answer directly below its question
       RT1-RT4_Question_Bank_Student.docx  student copy: questions only, with answer spaces
Also   courses/radiative-transfer/EXAM_proposed_questions_RT1-RT4.md
    -> RT1-RT4_Proposed_Exam_Questions.docx  two 25-mark questions with model answers, for the examiner
       courses/radiative-transfer/EXAM_proposed_questions_plain.tex
    -> RT1-RT4_Proposed_Exam_Questions_plain.docx  the same, plain layout without drawings

The LaTeX math ($...$, $$...$$) is converted by pandoc into native Word
equations, so every formula stays editable in Word's equation editor.
Answers use the paragraph style "Answer" (green bar and tint), defined in a
reference document generated on the fly from pandoc's default.
"""
import os
import re
import subprocess
import tempfile
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "courses", "radiative-transfer", "QB_RT1-RT4_question_bank.md")
OUT = os.path.join(ROOT, "RT1-RT4_Question_Bank.docx")
OUT_STUDENT = os.path.join(ROOT, "RT1-RT4_Question_Bank_Student.docx")
PROPOSAL_SRC = os.path.join(ROOT, "courses", "radiative-transfer", "EXAM_proposed_questions_RT1-RT4.md")
PROPOSAL_OUT = os.path.join(ROOT, "RT1-RT4_Proposed_Exam_Questions.docx")
PLAIN_SRC = os.path.join(ROOT, "courses", "radiative-transfer", "EXAM_proposed_questions_plain.tex")
PLAIN_OUT = os.path.join(ROOT, "RT1-RT4_Proposed_Exam_Questions_plain.docx")
BLANK = "\\_" * 12

ANSWER_STYLE = (
    '<w:style w:type="paragraph" w:customStyle="1" w:styleId="Answer">'
    '<w:name w:val="Answer"/><w:basedOn w:val="BodyText"/><w:qFormat/>'
    '<w:pPr><w:pBdr><w:left w:val="single" w:sz="18" w:space="6" w:color="2E8B57"/></w:pBdr>'
    '<w:shd w:val="clear" w:color="auto" w:fill="EEF7F0"/><w:spacing w:before="60" w:after="60"/>'
    '<w:ind w:left="284"/></w:pPr>'
    '<w:rPr><w:color w:val="1C3D2A"/></w:rPr></w:style>'
)


def split_blocks(text):
    return [b for b in re.split(r"\n\s*\n", text.strip("\n"))]


def parse_key(key):
    """Answer tables (Parts A, B) and model answers (Part C) from the answer-key section."""
    mcq = {m[0]: (m[1], m[2].strip()) for m in
           re.findall(r"^\| (A\d+) \| \*\*([A-D])\*\* \| (.*) \|$", key, flags=re.M)}
    fill = {m[0]: m[1].strip() for m in re.findall(r"^\| (B\d+) \| (.*) \|$", key, flags=re.M)}
    essays = {}
    part_c = key[key.index("## Part C"):]
    starts = list(re.finditer(r"^\*\*(C\d+)\.\*\* ", part_c, flags=re.M))
    for i, m in enumerate(starts):
        end = starts[i + 1].start() if i + 1 < len(starts) else len(part_c)
        essays[m.group(1)] = part_c[m.end():end].strip()
    return mcq, fill, essays


def answer_div(body):
    return '::: {custom-style="Answer"}\n' + body.strip() + "\n:::"


def wordify(md):
    """Small rewrites so every formula converts to a complete Word equation."""
    # pandoc's TeX reader rejects the old "{\rm eff}" style; use \mathrm
    md = re.sub(r"\{\\rm ([^{}]*)\}", r"{\\mathrm{\1}}", md)
    # units and formulas such as "K$^{-1}$", "sr$^{-1}$", "H$_2$O": give the script a base
    md = re.sub(r"([A-Za-z]+)\$([_^])(\{[^${}]*\}|\d)\$", r"$\\mathrm{\1}\2\3$", md)
    # an operator just before a blank ("$d\tau_\nu =$ ___") would leave an empty operand
    for tex, text in (("=", "="), ("+", "+"), ("\\times", "×"), ("\\sim", "~")):
        md = re.sub(r"\s*" + re.escape(tex) + r"\$(\s*\\_)", "$ " + text + r"\1", md)
    # a formula that starts with "=" ("1 AU $= 1.5\times10^{11}$")
    md = md.replace("$= ", "= $")
    return md


def merge(md):
    paper, key = md.split("\n# Answer Key and Model Answers\n")
    mcq, fill, essays = parse_key(key)
    assert len(mcq) == 20 and len(fill) == 20 and len(essays) == 4, (len(mcq), len(fill), len(essays))
    paper = paper.replace("The answer key and model answers follow the question paper.",
                          "Each answer is printed directly below its question.")
    out, pending = [], None
    for block in split_blocks(paper):
        qid = re.match(r"\*\*([ABC]\d+)\.\*\*", block)
        if pending and not block.startswith("- **"):
            out.append(pending)            # MCQ answer goes after its options list
            pending = None
        out.append(block)
        if qid:
            q = qid.group(1)
            if q.startswith("A"):
                letter, reason = mcq[q]
                pending = answer_div(f"**Answer: {letter}.** {reason}")
            elif q.startswith("B"):
                out.append(answer_div(f"**Answer:** {fill[q]}"))
            else:
                out.append(answer_div(f"**Model answer.** {essays[q]}"))
        elif pending and block.startswith("- **"):
            out.append(pending)
            pending = None
    if pending:
        out.append(pending)
    return "\n\n".join(out) + "\n"


def student(md):
    """The question paper alone, with a name line and answer spaces."""
    paper = md.split("\n# Answer Key and Model Answers\n")[0]
    paper = paper.replace("The answer key and model answers follow the question paper.",
                          "Write your answers in the spaces provided; write the essays on separate answer sheets.")
    title, rest = paper.split("\n", 1)
    name_line = f"**Name:** {BLANK}{BLANK}    **Student ID:** {BLANK}    **Date:** {BLANK}"
    out, in_mcq = [title, name_line], False
    for block in split_blocks(rest):
        if in_mcq and not block.startswith("- **"):
            in_mcq = False
        out.append(block)
        if re.match(r"\*\*A\d+\.\*\*", block):
            in_mcq = True
        elif in_mcq and block.startswith("- **"):
            out.append(f"**Answer:** {BLANK}")      # under the options list
            in_mcq = False
        elif block.startswith("## Part C"):
            out.append("*Answer all four questions on separate answer sheets. "
                       "Show your derivations and give numerical answers with units.*")
    return "\n\n".join(out) + "\n"


def plain_tex_for_word(tex):
    """Rewrite LaTeX layout that pandoc's Word writer drops or garbles."""
    tex = tex.replace("\\hfill ", " ")                       # keeps "[6 marks]" in headings
    def one_per_line(m):                                       # align* -> one equation per line
        rows = [r.strip() for r in m.group(1).split("\\\\") if r.strip()]
        return "\n".join("\\[ " + r.replace("&", "") + " \\]" for r in rows)
    tex = re.sub(r"\\begin\{align\*\}(.*?)\\end\{align\*\}", one_per_line, tex, flags=re.S)
    return re.sub(r"\{\\rm ([^{}]*)\}", r"{\\mathrm{\1}}", tex)


def reference_docx(path):
    raw = path + ".raw"
    subprocess.run(["pandoc", "-o", raw, "--print-default-data-file", "reference.docx"], check=True)
    with zipfile.ZipFile(raw) as zin, zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            buf = zin.read(item.filename)
            if item.filename == "word/styles.xml":
                buf = buf.decode("utf-8").replace("</w:styles>", ANSWER_STYLE + "</w:styles>").encode("utf-8")
            elif item.filename == "word/document.xml":    # A4 page, 2 cm margins
                s = buf.decode("utf-8")
                s = re.sub(r"<w:pgSz[^>]*/>", '<w:pgSz w:w="11906" w:h="16838"/>', s)
                s = re.sub(r"<w:pgMar[^>]*/>", '<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" '
                           'w:left="1134" w:header="567" w:footer="567" w:gutter="0"/>', s)
                buf = s.encode("utf-8")
            zout.writestr(item, buf)
    os.remove(raw)


def main():
    src = open(SRC, encoding="utf-8").read()
    with tempfile.TemporaryDirectory() as tmp:
        ref = os.path.join(tmp, "reference.docx")
        reference_docx(ref)
        proposal = open(PROPOSAL_SRC, encoding="utf-8").read()   # already carries its Answer blocks
        for md, out in ((merge(src), OUT), (student(src), OUT_STUDENT), (proposal, PROPOSAL_OUT)):
            md_path = os.path.join(tmp, "qb.md")
            with open(md_path, "w", encoding="utf-8") as f:
                f.write(wordify(md))
            subprocess.run(["pandoc", md_path, "--from", "markdown+tex_math_dollars+pipe_tables",
                            "--to", "docx", "--reference-doc", ref, "-o", out,
                            "--resource-path", os.path.dirname(SRC)], check=True)   # finds ../../figures
            print("wrote", out)
        tex_path = os.path.join(tmp, "plain.tex")
        with open(tex_path, "w", encoding="utf-8") as f:
            f.write(plain_tex_for_word(open(PLAIN_SRC, encoding="utf-8").read()))
        subprocess.run(["pandoc", tex_path, "--to", "docx", "--reference-doc", ref, "-o", PLAIN_OUT], check=True)
        print("wrote", PLAIN_OUT)


if __name__ == "__main__":
    main()
