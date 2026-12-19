from pathlib import Path
import sys, subprocess, os
sys.path.insert(0,'C:/Users/larry/.codex/plugins/cache/openai-primary-runtime/documents/26.1123.11515/skills/documents')
import render_docx
def doc_preview(doc_path, user_profile, convert_tmp_dir, stem, verbose=False):
    pdf_path = Path(convert_tmp_dir)/(stem+'.pdf')
    subprocess.run([r'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt\dependencies\node\bin\node.exe',str(Path(__file__).with_name('preview.mjs')),doc_path,str(pdf_path)],check=True)
    return str(pdf_path),"bundled artifact-tool"
try:
    render_docx._resolve_soffice()
except FileNotFoundError as e:
    print(e, "Using the bundled document renderer for conversion.",flush=True)
render_docx.convert_to_pdf=doc_preview
render_docx.main()
