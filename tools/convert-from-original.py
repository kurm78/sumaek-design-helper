import sys, re
src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()

def rep(old, new, count=1):
    global h
    n = h.count(old)
    if n != count:
        raise SystemExit(f'expected {count} got {n}: {old[:80]!r}')
    h = h.replace(old, new)

# ---- strip trial / netlify scripts ----
h = re.sub(r'<!-- This site is hosted on Netlify.*?-->\n', '', h, flags=re.S)
rep('<script src="/trial.js"></script>\n', '')
h = re.sub(r'<script async src="/\.netlify/scripts/hud[^>]*></script>\n?', '', h)
rep('<title>수맥 설계 도우미 v4</title>', '<title>수맥 설계 도우미</title>')

# ---- CSS for provider picker ----
rep('  .keyrow input { flex:1 1 280px; }',
    '  .keyrow input { flex:1 1 280px; }\n'
    '  .provrow { display:flex; gap:10px 14px; flex-wrap:wrap; align-items:center; margin-top:10px; }\n'
    '  .provrow .lbl { font-size:13px; font-weight:800; color:var(--blue-d); }\n'
    '  .provrow .seg { display:inline-flex; }\n'
    '  .provrow input#modelInput { flex:0 1 240px; min-width:160px; }\n'
    '  .keyhelp a { color:var(--blue); font-weight:700; }')

# ---- static HTML text ----
PV = '<span class="pvn">Gemini</span>'
rep('<span id="aiText">Gemini 연결 안 됨</span>', '<span id="aiText">AI 연결 안 됨</span>')
rep('<em>Gemini</em> 수업 설계 보조', '<em>AI</em>(Gemini · GPT) 수업 설계 보조')
rep('<b>Gemini</b>와 함께 시작하세요', '<b>AI</b>와 함께 시작하세요')
rep('''    <h2>✦ AI 연결: Gemini API 키</h2>
    <div class="hint">Google AI Studio에서 발급한 본인 키 · 이 브라우저(localStorage)에만 저장 · 요청 헤더로만 전송 · 코드·파일·주소에 남지 않음</div>
    <div class="keyrow">
      <input id="keyInput" type="password" autocomplete="off" spellcheck="false" placeholder="Gemini API 키 붙여넣기">''',
'''    <h2>✦ AI 연결: Gemini 또는 OpenAI(GPT) API 키</h2>
    <div class="hint">본인 키 · 이 브라우저(localStorage)에만 저장 · 요청 헤더로만 전송 · 코드·파일·주소에 남지 않음 · 두 키를 모두 저장해 두고 전환 가능</div>
    <div class="provrow">
      <span class="lbl">AI 선택</span>
      <div class="seg" id="provSeg"></div>
      <span class="lbl">모델</span>
      <input id="modelInput" type="text" autocomplete="off" spellcheck="false">
      <button class="sbtn" id="modelReset" type="button">기본값</button>
    </div>
    <div class="hint keyhelp" id="keyHelp" style="margin-top:6px"></div>
    <div class="keyrow">
      <input id="keyInput" type="password" autocomplete="off" spellcheck="false" placeholder="API 키 붙여넣기">''')
rep('분석할 때만 Gemini로 전송', '분석할 때만 선택한 AI(' + PV + ')로 전송')
rep('✦ Gemini로 교과서 분석', '✦ ' + PV + '로 교과서 분석')
rep('<span class="star">✦</span> Gemini 수업 초안 생성', '<span class="star">✦</span> ' + PV + ' 수업 초안 생성')
rep('<b>Google 검색으로 근거 찾기</b>', '<b><span class="svn">Google 검색</span>으로 근거 찾기</b>')
rep('<i></i>Gemini가 검색하고 작성하는 중', '<i></i>' + PV + '가 검색하고 작성하는 중')
rep('입력 정보는 생성을 위해 Google Gemini API로 전송', '입력 정보는 생성을 위해 선택한 AI API(<span class="pvf">Google Gemini</span>)로 전송')
rep('<span class="aimark">✦ Gemini 생성</span>', '<span class="aimark">✦ ' + PV + ' 생성</span>')
rep('고르면, Gemini가 그 요소만으로', '고르면, ' + PV + '가 그 요소만으로')

# ---- JS config ----
rep('''const MODEL = 'gemini-flash-latest';
const ENDPOINT = 'https://generativelanguage.googleapis.com/v1beta/models/' + MODEL + ':generateContent';
const KEY_NAME = 'sumaekGeminiKey';''',
'''// 공급자: Gemini(Google) 또는 OpenAI(GPT). 키·모델은 공급자마다 따로 이 브라우저에 저장
const PROVIDERS = {
  gemini: { label: 'Gemini', full: 'Google Gemini', search: 'Google 검색', keyName: 'sumaekGeminiKey', modelName: 'sumaekGeminiModel', defModel: 'gemini-flash-latest',
    placeholder: 'Gemini API 키 붙여넣기 (AIza…)', help: 'Google AI Studio(aistudio.google.com) → Get API key 에서 발급' },
  openai: { label: 'GPT', full: 'OpenAI GPT', search: '웹 검색', keyName: 'sumaekOpenAIKey', modelName: 'sumaekOpenAIModel', defModel: 'gpt-5-mini',
    placeholder: 'OpenAI API 키 붙여넣기 (sk-…)', help: 'OpenAI 플랫폼(platform.openai.com) → API keys 에서 발급 · 결제 등록(크레딧) 필요' }
};
const PROV_NAME = 'sumaekProvider';
function lsGet(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
function lsSet(k, v) { try { localStorage.setItem(k, v); return true; } catch (e) { return false; } }
let provider = PROVIDERS[lsGet(PROV_NAME)] ? lsGet(PROV_NAME) : 'gemini';
const P = () => PROVIDERS[provider];
const PV = () => P().label;
const SV = () => P().search;
function curModel() { return (lsGet(P().modelName) || '').trim() || P().defModel; }
let MODEL = curModel();
let KEY_NAME = P().keyName;''')

rep("// ===== JSON 계약 (Gemini responseSchema) =====", "// ===== JSON 계약 (Gemini responseSchema 형식 · OpenAI용은 호출할 때 JSON Schema로 변환) =====")

# key storage / status
rep('''function renderKeyStatus() {
  const r = readKey();''',
'''function setProvider(p) {
  provider = p; lsSet(PROV_NAME, p); KEY_NAME = P().keyName; MODEL = curModel(); comboRejected = false;
  renderProvider(); renderKeyStatus();
  if (!busy) $('genBtn').firstChild.textContent = lastResult ? '✦ ' + PV() + '로 다시 생성하기' : '✦ ' + PV() + '로 생성하기';
}
function renderProvider() {
  seg($('provSeg'), Object.keys(PROVIDERS), provider, v => setProvider(v), v => PROVIDERS[v].full);
  $('modelInput').value = curModel(); $('modelInput').placeholder = P().defModel;
  $('keyHelp').textContent = P().help + ' · 모델 기본값 ' + P().defModel + ' (바꿀 때만 수정)';
  $('keyInput').placeholder = P().placeholder;
  document.querySelectorAll('.pvn').forEach(n => { n.textContent = PV(); });
  document.querySelectorAll('.pvf').forEach(n => { n.textContent = P().full; });
  document.querySelectorAll('.svn').forEach(n => { n.textContent = SV(); });
}
function renderKeyStatus() {
  const r = readKey();''')
rep("if (r.key) { $('aiText').textContent = 'Gemini 연결됨 (키 '", "if (r.key) { $('aiText').textContent = PV() + ' 연결됨 (키 '")
rep("else { $('aiText').textContent = 'Gemini 연결 안 됨 · 키 필요';", "else { $('aiText').textContent = PV() + ' 연결 안 됨 · 키 필요';")
rep("renderKeyStatus(); showMsg('ok', 'API 키 저장 완료 · Gemini 연결 준비');", "renderKeyStatus(); showMsg('ok', 'API 키 저장 완료 · ' + PV() + ' 연결 준비');")
rep("$('keyBtn').onclick = () =>",
'''$('modelInput').onchange = () => { const v = $('modelInput').value.trim(); if (/\\s/.test(v)) { $('keyErr').textContent = '모델 이름에 공백 불가'; return; } lsSet(P().modelName, v); MODEL = curModel(); renderProvider(); renderKeyStatus(); };
$('modelReset').onclick = () => { try { localStorage.removeItem(P().modelName); } catch (e) { /* 무시 */ } MODEL = curModel(); renderProvider(); renderKeyStatus(); };
$('keyBtn').onclick = () =>''')

# prompt text
rep("(f.useSearch ? '- Google 검색으로 역사적", "(f.useSearch ? '- ' + SV() + '으로 역사적")

# ---- API layer ----
rep('''// ===== Gemini 호출: 키는 요청 헤더로만 전달''', '''// ===== AI 호출(Gemini · OpenAI): 키는 요청 헤더로만 전달''')
rep('''async function post(key, body) {
  const ctrl = new AbortController(); const timer = setTimeout(() => ctrl.abort(), TIMEOUT_MS);
  try { return await fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', 'x-goog-api-key': key }, body: JSON.stringify(body), signal: ctrl.signal }); }''',
'''async function post(key, body) {
  const ctrl = new AbortController(); const timer = setTimeout(() => ctrl.abort(), TIMEOUT_MS);
  const isOA = provider === 'openai';
  const url = isOA ? 'https://api.openai.com/v1/responses' : 'https://generativelanguage.googleapis.com/v1beta/models/' + encodeURIComponent(MODEL) + ':generateContent';
  const headers = isOA ? { 'Content-Type': 'application/json', 'Authorization': 'Bearer ' + key } : { 'Content-Type': 'application/json', 'x-goog-api-key': key };
  try { return await fetch(url, { method: 'POST', headers, body: JSON.stringify(body), signal: ctrl.signal }); }''')
rep('''async function callGemini(key, userText, schema, useSearch, extraParts, sysText) {
  extraParts = extraParts || [];''',
'''async function callGemini(key, userText, schema, useSearch, extraParts, sysText) {
  MODEL = curModel();
  if (provider === 'openai') return callOpenAI(key, userText, schema, useSearch, extraParts || [], sysText);
  extraParts = extraParts || [];''')

OPENAI = r'''
// ----- OpenAI(Responses API) -----
// Gemini 형식 스키마(type: 'OBJECT' 등) → JSON Schema. 모든 속성이 required면 strict 모드 사용
function toJsonSchema(s, st) {
  const o = {};
  if (s.type) o.type = String(s.type).toLowerCase();
  if (s.description) o.description = s.description;
  if (s.enum) o.enum = s.enum.slice();
  if (o.type === 'object') {
    const props = s.properties || {}; const keys = Object.keys(props);
    o.properties = {}; keys.forEach(k => { o.properties[k] = toJsonSchema(props[k], st); });
    o.required = (s.required || []).slice(); o.additionalProperties = false;
    if (keys.some(k => !o.required.includes(k))) st.strict = false;
  }
  if (o.type === 'array') {
    o.items = s.items ? toJsonSchema(s.items, st) : { type: 'string' };
    if (s.minItems != null) { o.minItems = Number(s.minItems); st.strict = false; }
    if (s.maxItems != null) { o.maxItems = Number(s.maxItems); st.strict = false; }
  }
  if (s.nullable) { o.type = [o.type, 'null']; }
  return o;
}
function oaContent(extraParts, text) {
  const c = [];
  extraParts.forEach((p, i) => {
    if (p.inlineData && p.inlineData.mimeType === 'application/pdf') c.push({ type: 'input_file', filename: 'textbook' + (i ? i : '') + '.pdf', file_data: 'data:application/pdf;base64,' + p.inlineData.data });
    else if (p.inlineData) c.push({ type: 'input_image', image_url: 'data:' + p.inlineData.mimeType + ';base64,' + p.inlineData.data });
    else if (p.text) c.push({ type: 'input_text', text: p.text });
  });
  c.push({ type: 'input_text', text });
  return c;
}
async function callOpenAI(key, userText, schema, useSearch, extraParts, sysText) {
  const st = { strict: true }; const js = toJsonSchema(schema, st);
  const reasoning = /^(gpt-5|o\d)/i.test(MODEL);
  const tries = useSearch
    ? [{ search: true, schema: true }, { search: true, schema: false }, { search: false, schema: true }].filter(t => !(t.search && t.schema && comboRejected))
    : [{ search: false, schema: true }];
  let lastErr = null;
  for (const t of tries) {
    const text = t.schema ? userText : userText + '\n\n[출력 형식]\n코드블록 없이 아래 구조의 JSON 객체 하나만 출력한다.\n' + JSON.stringify(skeleton(schema));
    const body = { model: MODEL, instructions: sysText || SYSTEM_INSTRUCTION, input: [{ role: 'user', content: oaContent(extraParts, text) }], max_output_tokens: reasoning ? 32000 : 16384, store: false };
    if (reasoning) body.reasoning = { effort: 'low' };
    if (t.schema) body.text = { format: { type: 'json_schema', name: 'sumaek_output', schema: js, strict: st.strict } };
    if (t.search) body.tools = [{ type: 'web_search' }];
    const res = await post(key, body);
    let data = null; try { data = await res.json(); } catch (e) { data = null; }
    if (!res.ok) {
      const er = (data && data.error) || {}; const apiMsg = er.message || ''; const apiCode = er.code || er.type || '';
      if (res.status === 429 || /insufficient_quota|rate_limit/i.test(apiCode)) throw appError('quota');
      if (res.status === 401 || /invalid_api_key/i.test(apiCode)) throw appError('auth');
      if (res.status === 404 || /model_not_found/i.test(apiCode) || /model .*(does not exist|not found)/i.test(apiMsg)) throw appError('model');
      if (res.status >= 500) throw appError('server');
      if (res.status === 413 || (extraParts.length && res.status === 400 && /pdf|file|document|payload|size|mime/i.test(apiMsg))) throw appError('pdf');
      if ((res.status === 400 || res.status === 403) && tries.length > 1 && t.search) {
        if (t.schema && res.status === 400) comboRejected = true;
        lastErr = appError(res.status === 403 ? 'auth' : 'request', res.status); continue;
      }
      if (res.status === 403) throw appError('auth');
      throw appError('request', res.status);
    }
    if (!data) throw appError('empty');
    const outItems = Array.isArray(data.output) ? data.output : [];
    const parts = []; const sources = []; const seen = new Set(); const queries = [];
    outItems.forEach(it => {
      if (it.type === 'web_search_call' && it.action && it.action.query) queries.push(it.action.query);
      if (it.type !== 'message') return;
      (it.content || []).forEach(c => {
        if (c.type === 'refusal') throw appError('blocked');
        if (c.type !== 'output_text') return;
        parts.push(c.text || '');
        (c.annotations || []).forEach(a => { if (a.type === 'url_citation' && a.url && !seen.has(a.url)) { seen.add(a.url); sources.push({ web: { uri: a.url, title: a.title || a.url } }); } });
      });
    });
    const cut = data.status === 'incomplete' && data.incomplete_details && data.incomplete_details.reason === 'max_output_tokens';
    if (data.status === 'incomplete' && data.incomplete_details && data.incomplete_details.reason === 'content_filter') throw appError('blocked');
    let out = parts.join('');
    if (!out.trim()) throw appError(cut ? 'cut' : 'empty');
    if (!t.schema) { out = out.replace(/^\s*```(?:json)?/i, '').replace(/```\s*$/, ''); const a = out.indexOf('{'), b = out.lastIndexOf('}'); if (a >= 0 && b > a) out = out.slice(a, b + 1); }
    let obj; try { obj = JSON.parse(out); } catch (e) { throw appError(cut ? 'cut' : 'json'); }
    const grounding = sources.length || queries.length ? { groundingChunks: sources, webSearchQueries: queries } : null;
    return { obj, grounding, searchUsed: t.search, searchDropped: useSearch && !t.search };
  }
  throw lastErr || appError('request');
}
function appError(code, detail) {'''
rep('\nfunction appError(code, detail) {', OPENAI)

rep("  auth: 'API 키 인증 실패\\n· 상단 [키 관리]에서 키 다시 붙여넣기\\n· AI Studio의 API keys 화면에서 키 상태 확인',",
    "  auth: 'API 키 인증 실패\\n· 상단 [키 관리]에서 선택한 AI(Gemini/GPT)와 키 종류가 맞는지 확인\\n· AI Studio 또는 OpenAI 플랫폼의 API keys 화면에서 키 상태 확인',")
rep("  quota: '호출 한도 초과(429) · 자동 재시도 없음\\n· 1분 뒤 다시 누르기 · 검색 연동을 끄면 한도 절약',",
    "  quota: '호출 한도 초과 또는 크레딧 부족(429) · 자동 재시도 없음\\n· 1분 뒤 다시 누르기 · 검색 연동을 끄면 한도 절약\\n· OpenAI는 결제 등록·잔액 확인',")
rep("  server: 'Gemini 서버 혼잡 · 잠시 뒤 다시 누르기',", "  server: 'AI 서버 혼잡 · 잠시 뒤 다시 누르기',")
rep("  model: '모델을 찾을 수 없음 · 코드 맨 위 MODEL 값이 지원되는 Flash 모델인지 확인',",
    "  model: '모델을 찾을 수 없음 · [키 관리]의 모델 이름 확인 · [기본값] 누르면 기본 모델로 복귀',")
rep("  pdf: 'Gemini가 PDF를 받지 못함", "  pdf: 'AI가 PDF를 받지 못함")

# runtime messages
rep("if (lastMeta.searchDropped) box.append(el('div', 'Google 검색 연동 거절 → 검색 없이 생성', 'hint'));",
    "if (lastMeta.searchDropped) box.append(el('div', SV() + ' 연동 거절 → 검색 없이 생성', 'hint'));")
rep("box.append(el('b', 'Google 검색 근거 ' + chunks.length + '건'), el('span', ' · Gemini 참고 웹 문서 · 출처가 있어도 교사 확인 필요', 'hint'));",
    "box.append(el('b', '웹 검색 근거 ' + chunks.length + '건'), el('span', ' · AI 참고 웹 문서 · 출처가 있어도 교사 확인 필요', 'hint'));")
rep("m.searchUsed ? 'Google 검색 연동' : '검색 없음'", "m.searchUsed ? '웹 검색 연동' : '검색 없음'")
rep("'수맥 설계 도우미 · Gemini가 생성한 수업 초안(교사 확인 전)'", "'수맥 설계 도우미 · ' + PV() + '가 생성한 수업 초안(교사 확인 전)'")
rep("showMsg('info', '교과서 PDF 올림 · [Gemini로 교과서 분석] 누르기');", "showMsg('info', '교과서 PDF 올림 · [' + PV() + '로 교과서 분석] 누르기');")
rep("el('span', '✦ Gemini 교과서 분석', 'aimark')", "el('span', '✦ AI 교과서 분석', 'aimark')")
rep("showMsg('info', 'Gemini 교과서 PDF 분석 중", "showMsg('info', PV() + ' 교과서 PDF 분석 중")
rep("$('genBtn').firstChild.textContent = on ? '✦ Gemini가 작성 중…' : (lastResult ? '✦ Gemini로 다시 생성하기' : '✦ Gemini로 생성하기');",
    "$('genBtn').firstChild.textContent = on ? '✦ ' + PV() + '가 작성 중…' : (lastResult ? '✦ ' + PV() + '로 다시 생성하기' : '✦ ' + PV() + '로 생성하기');")
rep("showMsg('error', '필수 항목 미입력 · Gemini 호출하지 않음');", "showMsg('error', '필수 항목 미입력 · AI 호출하지 않음');")
rep("(r.searchUsed ? ' · Google 검색 연동' : '')", "(r.searchUsed ? ' · ' + SV() + ' 연동' : '')")
rep("'수맥 설계 도우미 · Gemini가 생성한 수업 초안(교사 확인용)'", "'수맥 설계 도우미 · AI가 생성한 수업 초안(교사 확인용)'")
rep("$('wbGen').firstChild.textContent = '✦ Gemini가 활동지 구성 중…';", "$('wbGen').firstChild.textContent = '✦ ' + PV() + '가 활동지 구성 중…';")

rep("renderKeyStatus(); renderPicker(); syncPicked(); renderTb();", "renderProvider(); renderKeyStatus(); renderPicker(); syncPicked(); renderTb();\n$('genBtn').firstChild.textContent = '✦ ' + PV() + '로 생성하기';")
open(dst, 'w', encoding='utf-8').write(h)
print('ok', len(h))
