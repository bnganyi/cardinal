"""One command for the release:  python3 make_release.py
Order: artwork -> print and email -> templates -> fonts -> render -> guidelines -> manifest/README -> checks -> zip."""
import sys, shutil, subprocess
import build_release as B
import assets as A
from assets import *
import print_email as PE
import lockup_boundary as LB

def stage_artwork():
    B.clean(); shutil.rmtree(os.path.join(R, 'print'), ignore_errors=True); shutil.rmtree(os.path.join(R, 'email'), ignore_errors=True)
    A.MANIFEST.clear(); A.JOBS.clear()
    B.build_palette(); B.build_wordmarks(); B.build_masters(); B.build_compact(); B.build_favicons_avatars(); B.build_app_icons(); B.build_product_favicons(); B.build_products()
    PE.build_print(); PE.build_email()
    LB.write_outputs(LB.evaluate())

def render():
    json.dump(A.JOBS, open(os.path.join(HERE, '_jobs_all.json'), 'w'))
    r = subprocess.run([sys.executable, os.path.join(HERE, 'render.py'), os.path.join(HERE, '_jobs_all.json')], capture_output=True, text=True); print(r.stdout, r.stderr[-800:])
    os.remove(os.path.join(HERE, '_jobs_all.json'))

import templates as T, guidelines as GL

def fonts():
    G = os.path.join(R, 'fonts'); shutil.rmtree(G, ignore_errors=True); os.makedirs(os.path.join(G, 'licences'), exist_ok=True)
    FD = os.path.join(SRC, 'fonts')
    for src, dst, lic in (('Sora.ttf', 'Sora[wght].ttf', 'sora'), ('Inter.ttf', 'Inter[opsz,wght].ttf', 'inter'), ('IBMPlexMono-Regular.ttf', 'IBMPlexMono-Regular.ttf', 'ibmplexmono'), ('IBMPlexMono-Medium.ttf', 'IBMPlexMono-Medium.ttf', 'ibmplexmono')):
        shutil.copy(os.path.join(FD, src), os.path.join(G, dst))
        reg(f'fonts/{dst}', f'{dst.split("[")[0].split(".")[0]}: unmodified upstream font file.', 'n/a', 'font', 'Third-party (SIL OFL 1.1)', 'Google Fonts repository, ofl/' + lic, 'Redistribute with the licence text in fonts/licences.', 'fonts')
    for lic, nm in (('sora', 'Sora'), ('inter', 'Inter'), ('ibmplexmono', 'IBM Plex Mono')):
        shutil.copy(os.path.join(HERE, 'licences', f'OFL-{lic}.txt'), os.path.join(G, 'licences', f'OFL-{lic}.txt'))
        reg(f'fonts/licences/OFL-{lic}.txt', f'{nm}: SIL Open Font License 1.1 text and copyright.', 'n/a', 'text', 'Third-party (SIL OFL 1.1)', 'Google Fonts repository', '', 'fonts')
    subprocess.run([sys.executable, os.path.join(HERE, 'make_static_fonts.py'), G], check=True, capture_output=True, cwd=HERE)
    for f_ in sorted(os.listdir(os.path.join(G, 'static'))):
        reg(f'fonts/static/{f_}', f'{f_[:-4]}: static instance pinned from the upstream variable font (outlines unchanged), for Word and PowerPoint.', 'n/a', 'font', 'Third-party (SIL OFL 1.1)', 'make_static_fonts.py', 'Sora and Inter declare no Reserved Font Name.', 'fonts')

def r3_sections():
    out = os.path.join(HERE, '_stage', 'r3')
    if not os.path.exists(os.path.join(out, '28-4g-sora-light-at-actual-size.png')):
        review = os.path.join(SRC, '..', 'round-3', 'Cardinal_Corporate_Identity_Round_3_Review.html')
        subprocess.run(['node', os.path.join(HERE, 'shoot_r3_sections.js'), 'file://' + os.path.abspath(review), out], env=NODE_ENV, check=True, capture_output=True)

def previews():
    """Render the print and Office files to images for the guidelines and the adoption handoff (LibreOffice stands in for Word and PowerPoint)."""
    pv = os.path.join(HERE, '_stage', 'preview'); shutil.rmtree(pv, ignore_errors=True); os.makedirs(pv); fg = os.path.join(R, 'guidelines', 'figures'); os.makedirs(fg, exist_ok=True)
    subprocess.run(['pdftoppm', '-r', '220', '-png', os.path.join(R, 'print', 'cardinal-business-card-85x55-bleed3.pdf'), os.path.join(pv, 'card')], check=True)
    shutil.copy(os.path.join(pv, 'card-1.png'), os.path.join(fg, 'print-card-front.png')); shutil.copy(os.path.join(pv, 'card-2.png'), os.path.join(fg, 'print-card-back.png'))
    subprocess.run(['pdftoppm', '-r', '110', '-png', os.path.join(R, 'print', 'cardinal-letterhead-A4.pdf'), os.path.join(pv, 'lh')], check=True); shutil.copy(os.path.join(pv, 'lh-1.png'), os.path.join(fg, 'print-letterhead.png'))
    td = os.path.join(R, 'templates')
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', pv] + [os.path.join(td, x) for x in os.listdir(td)], capture_output=True, timeout=300)
    subprocess.run(['pdftoppm', '-r', '110', '-png', '-f', '1', '-l', '1', os.path.join(pv, 'Cardinal_Proposal_Template_v1.0.pdf'), os.path.join(pv, 'prop')], check=True)
    shutil.copy(os.path.join(pv, 'prop-1.png'), os.path.join(fg, 'print-proposal-cover.png'))
    subprocess.run(['pdftoppm', '-r', '70', '-png', os.path.join(pv, 'Cardinal_Presentation_Template_v1.0.pdf'), os.path.join(pv, 'deck')], check=True)
    shutil.copy(os.path.join(pv, 'deck-1.png'), os.path.join(fg, 'print-deck-title.png')); shutil.copy(os.path.join(pv, 'deck-5.png'), os.path.join(fg, 'print-deck-family.png'))
    shutil.copy(os.path.join(HERE, '_stage', 'email-preview.png'), os.path.join(fg, 'email-signature.png'))

def lockup_proofs():
    """Boundary proofs for the product lockups (Connect and Procurement) as pictures for the guidelines and the handoff."""
    st = os.path.join(HERE, '_stage', 'proofs'); shutil.rmtree(st, ignore_errors=True); os.makedirs(st)
    A.JOBS.clear(); A.JOBS.extend(LB.proof_jobs(st)); render()

def guidelines_pdf():
    tmp = GL.build()
    A.JOBS.clear(); A.JOBS.append(dict(type='pdf', html=tmp, out=os.path.join(R, 'guidelines', 'Cardinal_Brand_Guidelines_v1.0.pdf')))
    render(); os.remove(tmp)
    for f_ in sorted(os.listdir(os.path.join(R, 'guidelines', 'figures'))):
        reg(f'guidelines/figures/{f_}', 'Figure used in the guidelines (drawn mockup or preview render). Sample names and amounts are placeholders.', 'n/a', 'PNG', 'Illustrative', 'guidelines.prepare_figures / previews', 'Office previews are LibreOffice renders.', 'guidelines')
    reg('guidelines/Cardinal_Brand_Guidelines_v1.0.pdf', 'Cardinal Brand Guidelines v1.0, readable PDF.', 'n/a', 'A4 PDF', 'Release', 'guidelines.py', 'Links in the PDF point to the review branch on GitHub.', 'guidelines')
    reg('guidelines/Cardinal_Brand_Guidelines_v1.0.html', 'Editable source of the guidelines (self-contained HTML; relative links).', 'n/a', 'html', 'Release', 'guidelines.py', '', 'guidelines')

if __name__ == '__main__':
    shutil.rmtree(R, ignore_errors=True); stage_artwork(); render()
    shutil.rmtree(os.path.join(R, 'templates'), ignore_errors=True); T.build_templates(); fonts(); previews(); lockup_proofs(); r3_sections(); guidelines_pdf()
    print(len(A.MANIFEST), 'files registered')
    import finalise; finalise.main()
    import adoption_figs; adoption_figs.main()
