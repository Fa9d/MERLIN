"""Insere le bouton 'en danger maintenant' + la fonction crisisFlow dans ou-en-es-tu.html."""
from pathlib import Path

p = Path("ivia_site_v2/ou-en-es-tu.html")
txt = p.read_text(encoding="utf-8")

if "crisisFlow" in txt:
    print("Deja present - rien a faire")
else:
    # 1. bouton dans la navbar, apres le lien Prendre rendez-vous
    old_nav = '<a href="/reserver.html" class="bg-forest-deep text-white text-sm font-semibold px-4 py-2 rounded-[10px] hover:bg-forest transition-colors">Prendre rendez-vous</a>'
    new_nav = old_nav + '''
      <a href="#" onclick="crisisFlow(); return false;"
         class="text-red-600 font-semibold text-sm hover:underline ml-3">
        Je suis en danger maintenant
      </a>'''
    if old_nav in txt:
        txt = txt.replace(old_nav, new_nav, 1)
    else:
        raise SystemExit("Navbar non trouvee - verifie le fichier")

    # 2. fonction crisisFlow, apres la fonction answer
    anchor = "  // \u2500\u2500 Orientation"
    if anchor not in txt:
        anchor = "  // \u00e2\u201d\u20ac\u00e2\u201d\u20ac Orientation"
    fn = '''
  async function crisisFlow() {
    try {
      const r = await fetch('/api/v1/orientation', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          signaux: ['plan_suicidaire', 'moyens_letaux_disponibles']
        }),
      });
      const data = await r.json();
      ['intro', 'quiz', 'result'].forEach(id => {
        document.getElementById(id)?.classList.add('hidden');
      });
      const urg = document.getElementById('urgence');
      urg.innerHTML = `
        <div class="bg-white border-2 border-red-600 rounded-[20px] p-8 text-center">
          <h2 class="font-heading text-2xl font-bold text-red-700 mb-4">Danger immédiat</h2>
          <p class="text-red-700 leading-relaxed mb-4">${data.message || 'Appelle le 911.'}</p>
          <p class="text-xs text-red-700 mb-4">${data.avertissement || ''}</p>
          <a href="tel:911" class="block bg-red-600 text-white font-bold px-6 py-5 rounded-[14px] text-xl mb-4 hover:bg-red-700">Appeler 911</a>
          <a href="tel:988" class="block bg-white border border-red-600 text-red-700 font-semibold px-6 py-4 rounded-[14px] hover:bg-red-50">Appeler ou texter le 988 — 24/7</a>
        </div>`;
      urg.classList.remove('hidden');
    } catch (e) {
      document.getElementById('urgence').classList.remove('hidden');
    }
  }
'''
    idx = txt.find(anchor)
    if idx == -1:
        raise SystemExit("Ancre 'Orientation' non trouvee - verifie le fichier")
    txt = txt[:idx] + fn + "\n" + txt[idx:]

    p.write_text(txt, encoding="utf-8")
    print("OK - bouton et crisisFlow ajoutes")
