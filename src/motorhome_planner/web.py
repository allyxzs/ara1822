"""Trilingual page (EN default / PT / ES)."""
PAGE = r'''
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1822 — Motorhome Route Planner</title><style>
*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif;background:radial-gradient(900px 520px at 12% -10%,#facc1533,transparent 60%),radial-gradient(800px 500px at 95% 110%,#fb923c33,transparent 55%),#070d18;color:#eef6ff;min-height:100vh}
.wrap{max-width:1180px;margin:0 auto;padding:26px 20px 46px}
.top{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:8px;align-items:center;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:8px 14px;backdrop-filter:blur(10px)}
.lang button{border:0;cursor:pointer;border-radius:999px;padding:7px 16px;font-weight:800;background:transparent;color:#cfe6ff}
.lang button.on{background:#facc15;color:#10131a}
h1{font-size:clamp(28px,4.6vw,46px);margin:20px 0 6px;letter-spacing:-.02em}
.sub{color:#b9d2ea;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:22px}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:20px;backdrop-filter:blur(12px);box-shadow:0 24px 60px rgba(0,0,0,.35)}
.hero svg{width:100%;height:320px}
.tag{color:#facc15;font-weight:800;text-transform:uppercase;letter-spacing:.14em;font-size:12px}
textarea{width:100%;min-height:230px;border-radius:16px;border:1px solid rgba(255,255,255,.18);background:rgba(3,8,16,.72);color:#e8f4ff;padding:14px;font-family:ui-monospace,Menlo,monospace;font-size:13px;line-height:1.5}
input[type=range]{width:100%;accent-color:#facc15;height:34px}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
button.act{border:0;cursor:pointer;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(120deg,#facc15,#fb923c);color:#0c1210}
button.ghost{background:rgba(255,255,255,.09);color:#eaf5ff;border:1px solid rgba(255,255,255,.2)}
.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
.metric{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:14px}
.metric b{display:block;font-size:30px;color:#facc15;margin-top:4px}
.metric span{color:#b9d2ea;font-size:13px}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{padding:9px 8px;text-align:left;border-bottom:1px solid rgba(255,255,255,.1);overflow-wrap:anywhere}
th{color:#facc15}.warn{background:rgba(248,113,113,.13);border:1px solid rgba(248,113,113,.4);border-radius:16px;padding:12px 14px;margin:8px 0}
.okbox{background:rgba(74,222,128,.12);border:1px solid rgba(74,222,128,.35);border-radius:16px;padding:12px 14px}
.verdict{font-size:26px;font-weight:900;color:#facc15}
.foot{color:#93aec9;font-size:13px;line-height:1.6;margin-top:20px}
@media(max-width:820px){.grid{grid-template-columns:1fr!important}.hero{min-height:0!important}}
.grid{grid-template-columns:300px 1fr}.hero{grid-row:span 2;min-height:520px}.hero svg{height:430px}
</style></head><body><div class="wrap">
<div class="top"><span class="pill">● ARA 1822 · 127.0.0.1:18220</span>
<span class="pill lang" role="group" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></span></div>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="desc"></p><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card hero"><div class="tag" data-i18n="hero"></div><svg viewBox="0 0 800 430" role="img"><rect x="60" y="150" width="520" height="150" rx="42" fill="rgba(255,255,255,.08)" stroke="#facc15" stroke-width="5"/><path d="M580 190 L700 240 L716 300 L580 300 Z" fill="rgba(255,255,255,.08)" stroke="#facc15" stroke-width="5"/><rect x="105" y="185" width="120" height="70" rx="16" fill="#fb923c" opacity=".75"/><rect x="255" y="185" width="120" height="70" rx="16" fill="#facc15" opacity=".55"/><rect x="405" y="185" width="90" height="115" rx="14" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="4"/><circle cx="180" cy="315" r="42" fill="#0b1220" stroke="#facc15" stroke-width="8"/><circle cx="600" cy="315" r="42" fill="#0b1220" stroke="#facc15" stroke-width="8"/><path d="M30 372 H770" stroke="#fff" stroke-opacity=".35" stroke-width="6" stroke-dasharray="42 26"/><circle cx="120" cy="90" r="34" fill="#facc15"/><path d="M640 70 l14 30 32 4 -24 22 7 32 -29 -17 -29 17 7 -32 -24 -22 32 -4z" fill="#fb923c"/></svg><p class="sub" data-i18n="hero_label"></p></section>
<section class="card"><div class="tag" data-i18n="controls"></div><p class="sub" data-i18n="input"></p>
<label><span data-i18n="slider"></span>: <b id="sliderval"></b></label>
<input type="range" id="slider">
<textarea id="input" spellcheck="false"></textarea>
<div class="btns"><button class="act" id="analyze" data-i18n="analyze"></button><button class="act ghost" id="demo" data-i18n="demo"></button></div>
<p class="sub" id="msg"></p></section>
<section class="card"><div class="tag" data-i18n="results"></div>
<p><span data-i18n="verdict"></span>: <span class="verdict" id="verdict">—</span></p>
<div class="tag" data-i18n="metrics"></div><div class="metrics" id="metrics"></div>
<div class="tag" style="margin-top:16px" data-i18n="warnings"></div><div id="warnings"></div></section>
<section class="card"><div class="tag" data-i18n="rows"></div><div style="overflow-x:auto"><table id="rows"></table></div></section>
</div>
<p class="foot"><b data-i18n="limits"></b>: <span data-i18n="limits_text"></span><br><span data-i18n="privacy"></span></p>
</div><script>
const I18N={"en": {"subtitle": "Local planner — your data never leaves this machine.", "hero": "Route board", "controls": "Your plan (JSON)", "input": "Edit the JSON, move the slider, then analyze.", "analyze": "Analyze", "demo": "Load demo", "results": "Results", "metrics": "Key numbers", "warnings": "Warnings", "rows": "Details", "limits": "Honest limits", "privacy": "Private by design: 127.0.0.1 only, no cloud, no telemetry, no CDN.", "loading": "Analyzing…", "error": "Could not analyze: ", "verdict": "Verdict", "none": "No warnings. Nice and clear.", "language": "Language", "v_ready": "Ready", "v_caution": "Caution", "v_blocked": "Blocked", "v_go": "Go", "v_no_go": "No-go", "v_feasible": "Feasible", "v_none_feasible": "No feasible option", "s_ok": "OK", "s_blocked": "Blocked", "s_caution": "Caution", "s_feasible": "Feasible", "s_missed": "Missed", "s_too_small": "Too small", "s_above_skill": "Above skill", "s_tight": "Tight", "s_best": "Best", "title": "ARA 1822 — Motorhome Route Planner", "hero_label": "Camper van profile · stops along the road", "slider": "Vehicle height (m)", "limits_text": "It reasons only over stops and limits you type in. It does not know live road closures, real height restrictions or campsite availability — always confirm with official road signage and the campsite.", "desc": "Plans a motorhome route from your stops: leg distances, driving days, height-limit blocks, water/power hookup coverage and overnight cost.", "m_total_km": "Total distance", "m_nights": "Nights", "m_total_cost": "Overnight cost", "m_hookup_pct": "Hookup coverage", "m_longest_leg_km": "Longest leg", "m_driving_days": "Driving days", "w_height_blocked": "A stop has a height limit below your vehicle.", "w_long_leg": "A leg exceeds your daily driving limit.", "w_no_hookups": "A paid night has no hookups at all.", "r_name": "Stop", "r_km_from_start": "Km", "r_leg_km": "Leg km", "r_status": "Status", "r_hookups": "Hookups", "r_cost": "Cost"}, "pt": {"subtitle": "Planejador local — seus dados nunca saem desta máquina.", "hero": "Painel da rota", "controls": "Seu plano (JSON)", "input": "Edite o JSON, mova o controle e analise.", "analyze": "Analisar", "demo": "Carregar demo", "results": "Resultados", "metrics": "Números-chave", "warnings": "Alertas", "rows": "Detalhes", "limits": "Limites honestos", "privacy": "Privado por desenho: só 127.0.0.1, sem nuvem, sem telemetria, sem CDN.", "loading": "Analisando…", "error": "Não foi possível analisar: ", "verdict": "Veredito", "none": "Sem alertas. Tudo claro.", "language": "Idioma", "v_ready": "Pronto", "v_caution": "Cuidado", "v_blocked": "Bloqueado", "v_go": "Pode ir", "v_no_go": "Não vá", "v_feasible": "Viável", "v_none_feasible": "Nenhuma opção viável", "s_ok": "OK", "s_blocked": "Bloqueado", "s_caution": "Cuidado", "s_feasible": "Viável", "s_missed": "Perdido", "s_too_small": "Pequeno demais", "s_above_skill": "Acima do nível", "s_tight": "Apertado", "s_best": "Melhor", "title": "ARA 1822 — Planejador de Rota de Motorhome", "hero_label": "Perfil do motorhome · paradas pela estrada", "slider": "Altura do veículo (m)", "limits_text": "Ele raciocina só sobre paradas e limites que você digita. Não conhece interdições ao vivo, restrições reais de altura nem vagas em campings — confirme sempre na sinalização oficial e no camping.", "desc": "Planeja uma rota de motorhome a partir das suas paradas: distâncias entre trechos, dias de direção, bloqueios de altura, cobertura de água/energia e custo dos pernoites.", "m_total_km": "Distância total", "m_nights": "Noites", "m_total_cost": "Custo de pernoites", "m_hookup_pct": "Cobertura de ligações", "m_longest_leg_km": "Maior trecho", "m_driving_days": "Dias de direção", "w_height_blocked": "Uma parada tem limite de altura abaixo do seu veículo.", "w_long_leg": "Um trecho passa do seu limite diário de direção.", "w_no_hookups": "Uma noite paga não tem ligação nenhuma.", "r_name": "Parada", "r_km_from_start": "Km", "r_leg_km": "Trecho km", "r_status": "Estado", "r_hookups": "Ligações", "r_cost": "Custo"}, "es": {"subtitle": "Planificador local — tus datos nunca salen de esta máquina.", "hero": "Panel de la ruta", "controls": "Tu plan (JSON)", "input": "Edita el JSON, mueve el control y analiza.", "analyze": "Analizar", "demo": "Cargar demo", "results": "Resultados", "metrics": "Números clave", "warnings": "Avisos", "rows": "Detalles", "limits": "Límites honestos", "privacy": "Privado por diseño: solo 127.0.0.1, sin nube, sin telemetría, sin CDN.", "loading": "Analizando…", "error": "No se pudo analizar: ", "verdict": "Veredicto", "none": "Sin avisos. Todo claro.", "language": "Idioma", "v_ready": "Listo", "v_caution": "Precaución", "v_blocked": "Bloqueado", "v_go": "Adelante", "v_no_go": "No salir", "v_feasible": "Viable", "v_none_feasible": "Ninguna opción viable", "s_ok": "OK", "s_blocked": "Bloqueado", "s_caution": "Precaución", "s_feasible": "Viable", "s_missed": "Perdido", "s_too_small": "Demasiado pequeño", "s_above_skill": "Sobre el nivel", "s_tight": "Justo", "s_best": "Mejor", "title": "ARA 1822 — Planificador de Ruta en Autocaravana", "hero_label": "Perfil de la autocaravana · paradas en la ruta", "slider": "Altura del vehículo (m)", "limits_text": "Razona solo sobre paradas y límites que escribes. No conoce cierres en vivo, restricciones reales de altura ni disponibilidad en campings: confirma siempre con la señalización oficial y el camping.", "desc": "Planifica una ruta en autocaravana desde tus paradas: distancias entre tramos, días de conducción, bloqueos de altura, cobertura de agua/electricidad y coste de las noches.", "m_total_km": "Distancia total", "m_nights": "Noches", "m_total_cost": "Coste de noches", "m_hookup_pct": "Cobertura de conexiones", "m_longest_leg_km": "Tramo más largo", "m_driving_days": "Días de conducción", "w_height_blocked": "Una parada tiene un límite de altura menor que tu vehículo.", "w_long_leg": "Un tramo supera tu límite diario de conducción.", "w_no_hookups": "Una noche pagada no tiene ninguna conexión.", "r_name": "Parada", "r_km_from_start": "Km", "r_leg_km": "Tramo km", "r_status": "Estado", "r_hookups": "Conexiones", "r_cost": "Coste"}};const DEMO={"vehicle_height_m": 3.1, "max_drive_km_per_day": 320, "stops": [{"name": "Lagoa Serena", "km_from_start": 0, "height_limit_m": 4.0, "hookups": ["water", "power", "sewer"], "fee_per_night": 45, "nights": 2}, {"name": "Ponte Baixa", "km_from_start": 210, "height_limit_m": 2.9, "hookups": ["power"], "fee_per_night": 30, "nights": 1}, {"name": "Serra Alta", "km_from_start": 560, "height_limit_m": 3.6, "hookups": ["water", "power"], "fee_per_night": 55, "nights": 3}, {"name": "Vale do Rio", "km_from_start": 790, "height_limit_m": 4.2, "hookups": [], "fee_per_night": 0, "nights": 1}, {"name": "Praia do Farol", "km_from_start": 1040, "height_limit_m": 3.8, "hookups": ["water", "power", "sewer"], "fee_per_night": 70, "nights": 4}]};const SLIDER={"path": "vehicle_height_m", "min": 2.4, "max": 3.8, "step": 0.1};const API="/api/plan";
let lang=localStorage.getItem("ara1822-lang")||"en";if(!I18N[lang])lang="en";
const $=id=>document.getElementById(id);
function t(k){return (I18N[lang]&&I18N[lang][k])||I18N.en[k]||k}
function applyLang(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;localStorage.setItem("ara1822-lang",lang);
document.querySelectorAll("[data-i18n]").forEach(el=>{el.textContent=t(el.getAttribute("data-i18n"))});
document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.getAttribute("data-lang")===lang));
if(window.__last)render(window.__last)}
document.querySelectorAll("[data-lang]").forEach(b=>b.addEventListener("click",()=>{lang=b.getAttribute("data-lang");applyLang()}));
function syncSlider(){try{const o=JSON.parse($("input").value);o[SLIDER.path]=Number($("slider").value);$("input").value=JSON.stringify(o,null,2);$("sliderval").textContent=$("slider").value}catch(e){}}
$("slider").min=SLIDER.min;$("slider").max=SLIDER.max;$("slider").step=SLIDER.step;$("slider").value=DEMO[SLIDER.path];
$("slider").addEventListener("input",syncSlider);
function loadDemo(){$("input").value=JSON.stringify(DEMO,null,2);$("slider").value=DEMO[SLIDER.path];$("sliderval").textContent=DEMO[SLIDER.path]}
$("demo").addEventListener("click",()=>{loadDemo();analyze()});
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;")}
function render(r){window.__last=r;$("verdict").textContent=t("v_"+r.verdict);
$("metrics").innerHTML=r.metrics.map(m=>'<div class="metric"><span>'+esc(t("m_"+m.key))+'</span><b>'+esc(m.value)+(m.unit?' <small>'+esc(m.unit)+'</small>':'')+'</b></div>').join("");
$("warnings").innerHTML=r.warnings.length?r.warnings.map(w=>'<div class="warn">'+esc(t(w))+'</div>').join(""):'<div class="okbox">'+esc(t("none"))+'</div>';
if(r.rows.length){const keys=Object.keys(r.rows[0]);
$("rows").innerHTML="<tr>"+keys.map(k=>"<th>"+esc(t("r_"+k))+"</th>").join("")+"</tr>"+r.rows.map(row=>"<tr>"+keys.map(k=>"<td>"+esc(k==="status"?t("s_"+row[k]):row[k])+"</td>").join("")+"</tr>").join("")}}
async function analyze(){$("msg").textContent=t("loading");
try{const body=$("input").value;JSON.parse(body);
const res=await fetch(API,{method:"POST",headers:{"Content-Type":"application/json"},body:body});
const data=await res.json();if(!res.ok)throw new Error(data.error||res.status);
$("msg").textContent="";render(data)}catch(e){$("msg").textContent=t("error")+e.message}}
$("analyze").addEventListener("click",analyze);
loadDemo();applyLang();analyze();
</script></body></html>
'''
