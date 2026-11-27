from __future__ import annotations

import base64
from pathlib import Path

root = Path(__file__).resolve().parent
logo_path = Path('/home/ubuntu/upload/pasted_file_nalIJ4_image.png')
xlsx_path = root / 'node_modules/xlsx/dist/xlsx.full.min.js'
out_path = Path('/home/ubuntu/tcreview-standalone.html')

logo_data = 'data:image/png;base64,' + base64.b64encode(logo_path.read_bytes()).decode('ascii')
xlsx_bundle = xlsx_path.read_text(encoding='utf-8').replace('</script', '<\\/script')
pricing_bundle = (root / 'standalone_pricing.cjs').read_text(encoding='utf-8').replace('</script', '<\\/script')

html = r'''<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="color-scheme" content="light" />
  <title>티시테크 제작 견적검토 · 로컬 단독 실행본</title>
  <style>
    :root { --ink:#303534; --muted:#747977; --line:#e2e2de; --paper:#f3f1ec; --card:#fff; --teal:#4e7666; --teal-dark:#345e50; --lime:#9cad4f; --orange:#d8873c; --rail:#30312f; --danger:#ae5a48; }
    * { box-sizing:border-box; }
    html { scroll-behavior:smooth; }
    body { margin:0; background:var(--paper); color:var(--ink); font-family:"Noto Sans KR","Pretendard","Apple SD Gothic Neo",Arial,sans-serif; }
    button,input,textarea { font:inherit; }
    button { cursor:pointer; }
    button:focus-visible,input:focus-visible { outline:3px solid rgba(156,173,79,.45); outline-offset:2px; }
    .shell { min-height:100vh; display:flex; }
    .rail { position:fixed; inset:0 auto 0 0; width:216px; display:flex; flex-direction:column; padding:0 12px 16px; background:var(--rail); color:#f4f4f2; }
    .brand { display:flex; align-items:center; min-height:62px; padding:7px 9px; border:0; border-bottom:1px solid rgba(255,255,255,.11); background:transparent; color:#fff; text-align:left; }
    .brand img { width:129px; height:42px; object-fit:contain; object-position:left center; }
    .brand:hover img { opacity:.8; }
    .rail-service { display:grid; gap:4px; margin:19px 7px 12px; padding:12px 11px; border:1px solid rgba(255,255,255,.08); background:rgba(0,0,0,.13); }
    .rail-service span { color:#9fa59f; font-size:8px; font-weight:800; letter-spacing:.09em; }
    .rail-service strong { color:#fff; font-size:13px; letter-spacing:-.04em; }
    .rail-service small { color:#9ba09c; font-size:10px; }
    .rail-nav { display:grid; gap:2px; }
    .rail-nav a { position:relative; display:flex; align-items:center; gap:9px; min-height:42px; padding:11px 12px; color:#c6c9c6; font-size:12px; text-decoration:none; }
    .rail-nav a:hover,.rail-nav a.active { background:#484a47; color:#fff; }
    .rail-nav a.active:before { position:absolute; inset:0 auto 0 -12px; width:3px; background:#e09a51; content:""; }
    .rail-footer { display:flex; gap:9px; align-items:center; margin:auto 7px 0; padding-top:14px; border-top:1px solid rgba(255,255,255,.1); color:#a7aca7; font-size:9px; }
    .live-dot { width:8px; height:8px; border-radius:50%; background:#6aa18b; box-shadow:0 0 0 3px rgba(106,161,139,.12); }
    .rail-footer b { display:block; color:#d4d7d4; font-size:10px; }
    .page { width:calc(100% - 216px); margin-left:216px; }
    .topbar { position:sticky; top:0; z-index:5; min-height:58px; display:flex; align-items:center; justify-content:space-between; gap:20px; padding:0 24px; border-bottom:1px solid #e4e3df; background:rgba(255,255,255,.96); box-shadow:0 1px 2px rgba(33,34,32,.03); }
    .topnav { display:flex; align-self:stretch; align-items:stretch; }
    .topnav a { display:flex; align-items:center; padding:0 13px; border-bottom:2px solid transparent; color:#717775; font-size:11px; font-weight:700; text-decoration:none; }
    .topnav a.active,.topnav a:hover { border-bottom-color:#e09a51; color:#345e50; }
    .local-tag { display:flex; align-items:center; gap:6px; padding:7px 10px; border:1px solid #dbe4dd; background:#f8fbf8; color:#527666; font-size:10px; font-weight:800; }
    .local-tag i { width:7px; height:7px; border-radius:50%; background:#68a58b; }
    main { max-width:1420px; margin:0 auto; padding:20px 24px 70px; }
    .banner { display:grid; grid-template-columns:1fr auto; gap:24px; align-items:center; margin-bottom:18px; padding:22px 27px; border:1px solid #e4e2dc; background:#fff; }
    .kicker { margin:0 0 8px; color:#4e7666; font-size:10px; font-weight:900; letter-spacing:.13em; }
    h1,h2,h3,p { margin-top:0; }
    .banner h1 { margin-bottom:7px; font-size:24px; letter-spacing:-.055em; }
    .banner p:not(.kicker) { margin:0; color:var(--muted); font-size:12px; line-height:1.7; }
    .banner-side { min-width:215px; padding-left:22px; border-left:1px solid #ecebe7; }
    .banner-side span,.banner-side b { display:block; }
    .banner-side span { color:var(--muted); font-size:10px; }
    .banner-side b { margin-top:5px; color:var(--teal-dark); font-size:13px; }
    .card { border:1px solid var(--line); background:var(--card); box-shadow:0 4px 16px rgba(30,35,31,.025); }
    .intake { display:grid; grid-template-columns:.85fr 1.15fr; min-height:490px; }
    .intro { padding:34px; background:linear-gradient(145deg,#30312f,#3f5149); color:#f6f7f4; }
    .intro h2 { margin:9px 0 14px; font-size:clamp(27px,3vw,39px); line-height:1.17; letter-spacing:-.065em; }
    .intro h2 em { color:#d8e481; font-style:normal; }
    .intro > p:not(.kicker) { color:#cbd4cd; font-size:13px; line-height:1.8; }
    .intro .kicker { color:#d5df7c; }
    .priority { display:grid; gap:12px; margin-top:29px; padding-top:18px; border-top:1px solid rgba(255,255,255,.17); }
    .priority div { display:grid; grid-template-columns:19px 1fr; gap:9px; align-items:start; }
    .priority b { display:grid; place-items:center; width:19px; height:19px; border-radius:50%; background:rgba(216,228,129,.17); color:#d8e481; font-size:9px; }
    .priority strong,.priority small { display:block; }
    .priority strong { color:#eff5ee; font-size:11px; }.priority small { margin-top:2px; color:#bac9c0; font-size:10px; line-height:1.4; }
    .form-area { display:grid; align-content:start; gap:13px; padding:28px; }
    .steps { display:flex; flex-wrap:wrap; gap:7px; padding:8px; border:1px solid #dce5e1; background:#f7faf8; }
    .steps span { display:flex; align-items:center; gap:5px; color:#596868; font-size:10px; font-weight:800; }
    .steps b { display:grid; place-items:center; width:18px; height:18px; border-radius:50%; background:#e1efec; color:#345e50; font-size:9px; }
    .fields { display:grid; grid-template-columns:1fr 1fr 1fr; gap:10px; }
    label { display:grid; gap:6px; color:#4b5654; font-size:11px; font-weight:800; }
    label small { color:#858d8a; font-size:9px; font-weight:500; }
    input,textarea { width:100%; border:1px solid #d6dfdc; border-radius:4px; background:#fff; color:#26312f; }
    input { padding:9px 10px; font-size:12px; }
    textarea { min-height:76px; padding:10px; resize:vertical; font-size:12px; line-height:1.6; }
    .file-grid { display:grid; grid-template-columns:1fr 1fr; gap:10px; }
    .file-box { min-height:84px; padding:11px; border:1px solid #dce5e1; background:#f9fbfa; }
    .file-box strong,.file-box small { display:block; }.file-box strong { color:#3b4d49; font-size:11px; }.file-box small { min-height:28px; margin-top:4px; color:#788481; font-size:9px; line-height:1.45; }
    .file-box input { display:none; }
    .file-box label { display:inline-flex; width:auto; margin-top:5px; padding:7px 9px; border:1px solid #cbdad5; background:#fff; color:#416e61; cursor:pointer; font-size:10px; }
    .file-box.full { grid-column:1/-1; min-height:auto; }
    .sub-list { display:flex; flex-wrap:wrap; gap:6px; margin-top:6px; }
    .chip { display:inline-flex; align-items:center; gap:5px; padding:4px 6px; border:1px solid #dbe4df; background:#fff; color:#5b6965; font-size:9px; }
    .chip button { padding:0; border:0; background:none; color:#a15f26; font-size:12px; line-height:1; }
    .notice { display:flex; gap:7px; padding:10px; background:#fff8f0; color:#7d6751; font-size:9px; line-height:1.5; }
    .notice b { color:#ae6c2f; }
    .button-row { display:flex; flex-wrap:wrap; gap:8px; }
    button.primary,button.secondary,button.ghost { padding:10px 13px; border:1px solid transparent; border-radius:3px; font-size:11px; font-weight:800; }
    button.primary { background:#345e50; color:white; } button.primary:hover { background:#284b40; }
    button.secondary { border-color:#b9cdc5; background:#eff6f2; color:#345e50; } button.secondary:hover { background:#e3efe9; }
    button.ghost { border-color:#d7dfdb; background:#fff; color:#5b6965; } button.ghost:hover { background:#f5f7f5; }
    .section { margin-top:24px; scroll-margin-top:74px; }
    .section-head { display:flex; align-items:flex-end; justify-content:space-between; gap:16px; margin-bottom:12px; }
    .section-head h2 { margin:4px 0 0; font-size:19px; letter-spacing:-.05em; }.section-head span { color:var(--muted); font-size:10px; }
    .drawing-list { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); border-top:1px solid #eef1ef; }
    .drawing-row { display:grid; grid-template-columns:1fr auto; gap:10px; padding:13px 14px; border-right:1px solid #eef1ef; border-bottom:1px solid #eef1ef; }
    .drawing-row:nth-child(2n) { border-right:0; }.drawing-row h3 { overflow:hidden; margin:0; color:#384743; font-size:12px; text-overflow:ellipsis; white-space:nowrap; }.drawing-row p { margin:4px 0 0; color:#83908b; font-size:9px; }.role { display:inline-block; margin-bottom:7px; padding:2px 5px; background:#e8f1ed; color:#426c5c; font-size:8px; font-weight:900; }.role.sub { background:#f0f0ec; color:#6d736f; }.delete { align-self:start; padding:3px 5px; border:0; background:transparent; color:#a35d49; font-size:11px; }
    .manual-bom { display:flex; gap:8px; padding:12px 14px; border-bottom:1px solid #edf0ef; background:#f9fbfa; }.manual-bom input { min-width:0; }.manual-bom button { white-space:nowrap; }
    .table-wrap { overflow:auto; }.table-wrap table { width:100%; min-width:760px; border-collapse:collapse; }.table-wrap th { padding:10px 12px; background:#f6f8f7; color:#768280; font-size:9px; text-align:right; }.table-wrap th:nth-child(2),.table-wrap th:nth-child(3),.table-wrap td:nth-child(2),.table-wrap td:nth-child(3) { text-align:left; }.table-wrap td { padding:8px 12px; border-top:1px solid #edf0ef; color:#4b5955; font-size:10px; text-align:right; }.table-wrap td input { min-width:54px; padding:5px; font-size:10px; text-align:right; }.table-wrap td .row-delete { padding:2px 4px; border:0; background:transparent; color:#ad5b4c; }
    .result { display:none; }.result.visible { display:block; }
    .metrics { display:grid; grid-template-columns:1.8fr repeat(4,1fr); gap:10px; }.metric { min-height:112px; padding:16px; border:1px solid var(--line); background:#fff; }.metric.hero { background:#edf4e5; border-color:#d7e4bf; }.metric span,.metric small { display:block; color:#75817e; font-size:10px; }.metric strong { display:block; margin:15px 0 4px; color:#303b38; font-size:25px; letter-spacing:-.06em; }.metric.hero strong { color:#345e50; }.metric small { line-height:1.4; }
    .grid-two { display:grid; grid-template-columns:1.25fr .75fr; gap:12px; }
    .pad { padding:18px; }.pad h3 { margin:3px 0 14px; font-size:15px; letter-spacing:-.03em; }.eyebrow { margin:0; color:#4e7666; font-size:9px; font-weight:900; letter-spacing:.11em; }
    .labor-row { display:grid; grid-template-columns:1.25fr 1fr .8fr .8fr; align-items:center; gap:8px; min-height:39px; border-top:1px solid #edf0ef; font-size:11px; }.labor-row span { color:#697773; font-size:10px; }.labor-row b { text-align:right; }.labor-row small { color:#80908a; font-size:9px; }.labor-total { display:grid; grid-template-columns:1fr auto; margin-top:8px; padding-top:11px; border-top:1px solid #345e50; color:#345e50; font-size:12px; font-weight:900; }
    .equipment { display:grid; gap:0; }.equipment-row { display:grid; grid-template-columns:1.2fr .48fr .75fr; gap:10px; padding:12px 0; border-top:1px solid #edf0ef; }.equipment-row strong,.equipment-row small { display:block; }.equipment-row strong { font-size:11px; }.equipment-row small { margin-top:3px; color:#7a8783; font-size:9px; line-height:1.4; }.equipment-row b { text-align:right; color:#345e50; font-size:13px; }.equipment-row span { color:#75817e; font-size:10px; text-align:right; }
    .op-summary { display:grid; grid-template-columns:repeat(3,1fr); margin-bottom:12px; border:1px solid #dce5e1; }.op-summary div { padding:11px; border-right:1px solid #dce5e1; background:#fbfcfb; }.op-summary div:last-child { border:0; }.op-summary span,.op-summary b { display:block; }.op-summary span { color:#75817e; font-size:9px; }.op-summary b { margin-top:5px; font-size:14px; }
    .action-panel { display:flex; align-items:center; justify-content:space-between; gap:16px; margin-top:12px; padding:16px; background:#f8faf9; }.action-panel p { margin:4px 0 0; color:#74817d; font-size:10px; line-height:1.5; }.action-panel strong { font-size:12px; }
    .empty { padding:32px 16px; color:#7c8783; text-align:center; font-size:12px; }.empty b { color:#4e7666; }
    .toast { position:fixed; right:20px; bottom:20px; z-index:20; max-width:320px; padding:12px 14px; background:#30312f; color:#fff; box-shadow:0 10px 24px rgba(0,0,0,.2); font-size:11px; line-height:1.5; opacity:0; transform:translateY(12px); pointer-events:none; transition:.2s ease; }.toast.show { opacity:1; transform:translateY(0); }
    .drawing-inputs { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:6px; margin-top:12px; }.drawing-inputs label { gap:3px; color:#74817d; font-size:8px; }.drawing-inputs input { padding:6px; font-size:10px; }
    .price-panel { margin-top:20px; padding-top:18px; border-top:1px solid #d9e4dd; }
    .price-panel h4 { margin:4px 0 8px; font-size:14px; letter-spacing:-.03em; }
    .price-note { margin:8px 0; color:#77837f; font-size:10px; line-height:1.65; }
    .price-settings { margin:12px 0; padding:10px 12px; border:1px solid #dce5e1; background:#fafcfb; }
    .price-settings summary { cursor:pointer; color:#426c5c; font-size:11px; font-weight:800; }
    .price-settings .rate-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px; margin:10px 0; }
    .price-settings .rate-grid label { font-size:10px; }
    .price-toggle { display:flex; align-items:center; gap:7px; margin:12px 0; font-size:11px; }
    .price-toggle input { width:15px; height:15px; margin:0; }
    .price-breakdown { margin:0; }
    .price-breakdown div { display:flex; justify-content:space-between; gap:16px; padding:7px 0; border-bottom:1px solid #edf0ef; font-size:11px; }
    .price-breakdown dt { color:#697773; }.price-breakdown dd { margin:0; font-weight:700; }
    .price-warning { margin:10px 0; padding:9px; background:#fff8f0; color:#986844; font-size:10px; line-height:1.6; }
    .delivery-price { display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px; margin-top:14px; padding:16px; border:1px solid #d4e2bc; background:#edf4e5; }
    .delivery-price span,.delivery-price small { display:block; }.delivery-price span { color:#345e50; font-size:12px; font-weight:800; }.delivery-price small { margin-top:4px; color:#7c8974; font-size:9px; }.delivery-price strong { color:#345e50; font-size:26px; letter-spacing:-.04em; font-variant-numeric:tabular-nums; }
    @media (max-width:1050px) { .rail{width:72px;padding:0 9px}.brand{padding:8px 0;justify-content:center}.brand img{width:42px;object-position:left}.rail-service,.rail-nav span,.rail-footer div{display:none}.rail-nav a{justify-content:center;padding:10px}.rail-nav a.active:before{left:-9px}.page{width:calc(100% - 72px);margin-left:72px}.topnav a{padding:0 8px;font-size:10px}.intake{grid-template-columns:1fr}.metrics{grid-template-columns:repeat(3,1fr)}.metric.hero{grid-column:span 3}.drawing-list{grid-template-columns:1fr}.drawing-row{border-right:0}.grid-two{grid-template-columns:1fr} }
    @media (max-width:700px) { .rail{display:none}.page{width:100%;margin:0}.topbar{padding:0 14px}.topnav a{padding:0 7px;font-size:9px}.topnav a:nth-child(4){display:none}.local-tag{padding:6px;font-size:0}.local-tag i{margin:0}main{padding:14px 14px 48px}.banner{grid-template-columns:1fr;padding:18px}.banner-side{min-width:0;padding:12px 0 0;border-top:1px solid #ecebe7;border-left:0}.form-area,.intro{padding:22px}.fields,.file-grid,.metrics,.drawing-inputs{grid-template-columns:1fr}.metric.hero{grid-column:auto}.action-panel{align-items:flex-start;flex-direction:column}.op-summary{grid-template-columns:1fr}.op-summary div{border-right:0;border-bottom:1px solid #dce5e1}.op-summary div:last-child{border-bottom:0}.section-head{align-items:flex-start;flex-direction:column} }
    @media (max-width:400px) { .price-settings .rate-grid { grid-template-columns:1fr; }.delivery-price strong { font-size:22px; } }
    @media print { .rail,.topbar,.no-print,.toast{display:none!important}.page{width:100%;margin:0}main{max-width:none;padding:10mm}.card{box-shadow:none}.section{break-inside:avoid}.result{display:block!important} }
  </style>
</head>
<body>
  <div class="shell">
    <aside class="rail">
      <button id="logo-refresh" class="brand" type="button" aria-label="페이지 새로고침" title="페이지 새로고침"><img src="__LOGO_DATA__" alt="TC TAECHANG" /></button>
      <div class="rail-service"><span>LOCAL WORKSPACE</span><strong>제작 견적검토</strong><small>도면 · BOM · 공수</small></div>
      <nav class="rail-nav" aria-label="견적검토 메뉴">
        <a class="active" href="#overview"><span>▣</span><span>견적 현황</span></a>
        <a href="#workspace"><span>▤</span><span>도면·BOM 관리</span></a>
        <a href="#processes"><span>⌘</span><span>공정·인력</span></a>
        <a href="#output"><span>⇩</span><span>검토 산출물</span></a>
      </nav>
      <div class="rail-footer"><i class="live-dot"></i><div><b>로컬 단독 실행</b><span>외부 서버 연결 없음</span></div></div>
    </aside>
    <div class="page">
      <header class="topbar">
        <nav class="topnav" aria-label="상단 메뉴"><a class="active" href="#overview">견적 현황</a><a href="#workspace">도면·BOM</a><a href="#processes">공정·인력</a><a href="#output">산출물</a></nav>
        <div class="local-tag"><i></i>이 브라우저 로컬 저장</div>
      </header>
      <main>
        <section id="overview" class="banner">
          <div><p class="kicker">TC TECH / OFFLINE QUOTE REVIEW</p><h1>도면과 BOM을 모아 견적 검토를 시작하세요.</h1><p>이 파일은 독립 실행형 HTML입니다. 업로드한 파일은 외부 서버로 전송하지 않으며, 검토 설정과 BOM 데이터는 이 브라우저의 로컬 저장소에만 보관됩니다.</p></div>
          <div class="banner-side"><span>현재 작업공간</span><b id="banner-status">자료 입력 대기</b></div>
        </section>

        <section id="workspace" class="card intake">
          <div class="intro"><p class="kicker">OPEN / LOCAL REVIEW</p><h2>도면을 모아<br><em>바로 검토</em>하세요.</h2><p>Ass’y 대표 도면, 하위도면과 상세 BOM을 기준으로 제작 공수·설비 구성을 산정합니다. PDF의 도면 텍스트는 로컬 단독 실행 특성상 자동 판독하지 않으므로, 가공 표시는 아래 도면별 항목에 직접 입력해 주세요.</p>
            <div class="priority"><div><b>1</b><div><strong>상세 Excel BOM</strong><small>수량·중량·치수의 우선 기준</small></div></div><div><b>2</b><div><strong>Ass’y 및 하위도면</strong><small>하위도면별 가공 신호를 빠짐없이 입력</small></div></div><div><b>3</b><div><strong>로컬 XLSX 산출</strong><small>인터넷 연결 없이 검토서 다운로드</small></div></div></div>
          </div>
          <div class="form-area">
            <div class="steps"><span><b>01</b>기본 정보</span><span><b>02</b>Ass’y 도면</span><span><b>03</b>하위도면</span><span><b>04</b>BOM</span></div>
            <div class="fields"><label>검토 품번<input id="part-no" placeholder="예: 1318288" /><small>여러 BOM이면 입력 권장</small></label><label>모델명<input id="model" placeholder="예: Drive Chassis" /><small>검토서 제목에 사용</small></label><label>연간 생산량<input id="annual-qty" type="number" min="0" placeholder="예: 600" /><small>인력·설비 구성 산정</small></label></div>
            <div class="file-grid">
              <div class="file-box"><strong>Ass’y 대표 도면</strong><small id="assembly-name">PDF 또는 이미지 1장 선택</small><label>대표 도면 선택<input id="assembly-file" type="file" accept=".pdf,image/*" /></label></div>
              <div class="file-box"><strong>하위도면</strong><small>최대 12장 · 가공 항목은 도면별로 입력</small><label>하위도면 추가<input id="sub-files" type="file" accept=".pdf,image/*" multiple /></label><div id="sub-list" class="sub-list"></div></div>
              <div class="file-box full"><strong>상세 Excel BOM</strong><small id="bom-name">XLSX 또는 CSV를 선택하면 품번·재질·두께·폭·길이·수량·중량을 자동으로 찾습니다. 인식하지 못한 값은 아래 BOM 표에서 직접 수정할 수 있습니다.</small><label>BOM 선택<input id="bom-file" type="file" accept=".xlsx,.xls,.csv" /></label></div>
            </div>
            <div class="notice"><b>LOCAL</b><span>도면 파일 자체는 검토서에 저장하지 않습니다. 파일명·BOM·가공 입력값만 이 브라우저에 저장되며, PDF 도면의 가공 표시는 사용자가 확인 후 직접 기입합니다.</span></div>
            <div class="button-row"><button id="calculate" class="primary" type="button">견적검토서 만들기</button><button id="clear-all" class="ghost" type="button">로컬 자료 초기화</button></div>
          </div>
        </section>

        <section class="section card" aria-labelledby="drawings-title"><div class="section-head pad"><div><p class="eyebrow">DRAWING SCOPE</p><h2 id="drawings-title">Ass’y·하위도면 가공 범위</h2></div><span>수량과 가공 횟수는 대표 Ass’y 수량을 포함해 입력</span></div><div id="drawing-empty" class="empty">대표 도면과 하위도면을 등록하면 <b>도면별 가공 항목</b>을 입력할 수 있습니다.</div><div id="drawing-list" class="drawing-list"></div></section>

        <section class="section card" aria-labelledby="bom-title"><div class="section-head pad"><div><p class="eyebrow">BOM REVIEW</p><h2 id="bom-title">단품 BOM 구성</h2></div><span id="bom-summary">BOM을 선택하거나 행을 직접 추가하세요.</span></div><div class="manual-bom no-print"><input id="manual-part" placeholder="품번" /><input id="manual-material" placeholder="재질" /><input id="manual-thk" type="number" placeholder="두께 mm" /><input id="manual-width" type="number" placeholder="폭 mm" /><input id="manual-length" type="number" placeholder="길이 mm" /><input id="manual-qty" type="number" placeholder="수량" /><input id="manual-weight" type="number" placeholder="단중 kg" /><button id="add-bom" class="secondary" type="button">행 추가</button></div><div class="table-wrap"><table><thead><tr><th>No.</th><th>품번</th><th>재질</th><th>두께</th><th>폭</th><th>길이</th><th>수량</th><th>단중</th><th>총중량</th><th class="no-print">삭제</th></tr></thead><tbody id="bom-body"></tbody></table></div></section>

        <section id="review" class="section result"><div class="metrics" id="metrics"></div></section>
        <section id="processes" class="section result grid-two">
          <article class="card pad"><p class="eyebrow">PROCESS & WORKFORCE</p><h3>공정별 공수 및 필요 인력</h3><div id="labor-table"></div>
            <section class="price-panel" aria-labelledby="price-title">
              <p class="eyebrow">PREDICTED DELIVERY PRICE</p><h4 id="price-title">검토 내용 기반 대당 납품 가격</h4>
              <p class="price-note">BOM 중량과 검토한 공정 공수를 비용으로 환산합니다. <b>기본 단가는 예시 가정이며 실제 시세·확정 견적이 아닙니다.</b> 거래 조건에 맞춰 아래 단가를 수정하세요.</p>
              <details class="price-settings no-print"><summary>가격 산정 기준 / 단가 수정</summary>
                <label class="price-toggle"><input id="price-include-material" type="checkbox" checked>재료비 포함 (고객 사급이면 해제)</label>
                <div id="price-rate-fields" class="rate-grid"></div>
                <p class="price-note">재료 단가는 모든 재질에 적용하는 평균 가정입니다. 가공 종합 단가는 작업자·설비사용·소모품 포함으로 가정하여 일반 작업비와 중복 계산하지 않습니다. 이윤은 매출 이익률이 아닌 <b>원가 가산율</b>입니다.</p>
                <button id="price-reset" class="ghost" type="button">예시 단가로 되돌리기</button>
              </details>
              <div id="price-breakdown"></div>
              <p class="price-note">단품 외주·구매품·검사·특수 후처리·신규 설비 투자금은 별도 가산하지 않습니다. 필요한 비용은 작업 단가나 간접비에 반영하세요. 입력 자료 누락과 거래 조건에 따라 실제 가격은 달라질 수 있습니다.</p>
              <div class="delivery-price" role="status" aria-live="polite"><div><span>예측 대당 납품 가격</span><small id="price-scope">VAT 별도 · 1,000원 단위 올림</small></div><strong id="unit-delivery-price">산정 대기</strong></div>
            </section>
          </article>
          <article class="card pad"><p class="eyebrow">EQUIPMENT PROPOSAL</p><h3>인력 연동 설비 구성</h3><div id="equipment-table"></div></article>
        </section>
        <section class="section result card" id="machining-card"><div class="pad"><p class="eyebrow">MACHINING CALCULATION</p><h3>가공 산출 · Excel 기준 J/K/L/M</h3><div id="op-summary" class="op-summary"></div><p style="color:#74817d;font-size:10px;line-height:1.55">도면별로 입력한 면삭·Hole·황삭·정삭·세팅 값을 작업행으로 전개합니다. 각 작업행은 <b>M = J + (K × L)</b>을 사용하고, 가공·비가공 시간은 각각 ΣM ÷ 60으로 집계합니다.</p></div><div class="table-wrap"><table><thead><tr><th>No.</th><th>도면</th><th>작업</th><th>분류</th><th>F</th><th>G</th><th>H</th><th>I</th><th>J</th><th>K</th><th>L</th><th>M</th></tr></thead><tbody id="ops-body"></tbody></table></div></section>
        <section id="output" class="section result card"><div class="action-panel"><div><strong>독립형 견적검토서 다운로드</strong><p>요약, BOM, 가공 산출, 설비 구성을 다중 시트 XLSX로 저장합니다. 데이터는 이 브라우저에만 남습니다.</p></div><div class="button-row no-print"><button id="download-xlsx" class="primary" type="button">XLSX 다운로드</button><button id="print-review" class="secondary" type="button">인쇄 / PDF 저장</button></div></div></section>
      </main>
    </div>
  </div>
  <div id="toast" class="toast" role="status" aria-live="polite"></div>
  <script>__XLSX_BUNDLE__</script>
  <script>__PRICING_BUNDLE__</script>
  <script>
  (() => {
    const STORAGE_KEY = 'tcquote-standalone-v1';
    const Pricing = globalThis.TCQuotePricing;
    const DEFAULT = { partNo:'', model:'', annualQty:0, assembly:null, subDrawings:[], bomRows:[], results:null, pricing: { ...Pricing.DEFAULTS } };
    let state = loadState();
    const $ = (id) => document.getElementById(id);
    const n = (v) => { const value = Number(String(v ?? '').replace(/,/g,'')); return Number.isFinite(value) ? value : 0; };
    const round = (v,d=1) => { const x=10**d; return Math.round(v*x)/x; };
    const f = (v,d=0) => new Intl.NumberFormat('ko-KR',{minimumFractionDigits:d,maximumFractionDigits:d}).format(n(v));
    const esc = (v) => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    function uid(){ return Math.random().toString(36).slice(2,10); }
    function loadState(){ try { const loaded = { ...structuredClone(DEFAULT), ...JSON.parse(localStorage.getItem(STORAGE_KEY) || '{}') }; loaded.pricing = Pricing.normalize(loaded.pricing); return loaded; } catch { return structuredClone(DEFAULT); } }
    function saveState(){ localStorage.setItem(STORAGE_KEY, JSON.stringify({ ...state, results:null })); }
    function notify(text){ const el=$('toast'); el.textContent=text; el.classList.add('show'); clearTimeout(notify.timer); notify.timer=setTimeout(()=>el.classList.remove('show'),3300); }
    function invalidateReview(){ state.results=null; renderResults(); saveState(); }
    function updateBasics(invalidate=true){ state.partNo=$('part-no').value.trim(); state.model=$('model').value.trim(); state.annualQty=n($('annual-qty').value); if(invalidate)invalidateReview();else saveState(); }
    function bindBasics(){ ['part-no','model','annual-qty'].forEach(id => $(id).addEventListener('input', updateBasics)); }
    function loadBasics(){ $('part-no').value=state.partNo||''; $('model').value=state.model||''; $('annual-qty').value=state.annualQty||''; }
    function loadPricingControls(){
      $('price-include-material').checked=state.pricing.includeMaterial;
      for(const field of Pricing.FIELDS) $('price-'+field.key).value=state.pricing[field.key];
    }
    function bindPricing(){
      $('price-rate-fields').innerHTML=Pricing.FIELDS.map(field=>`<label>${field.label}<input id="price-${field.key}" type="number" min="0" max="${field.max}" step="${field.step}" value="${state.pricing[field.key]}"></label>`).join('');
      loadPricingControls();
      for(const field of Pricing.FIELDS){
        const input=$('price-'+field.key);
        input.addEventListener('input',()=>{state.pricing=Pricing.normalize({...state.pricing,[field.key]:input.value});saveState();renderPrice();});
        input.addEventListener('change',()=>{input.value=state.pricing[field.key];});
      }
      $('price-include-material').addEventListener('change',event=>{state.pricing=Pricing.normalize({...state.pricing,includeMaterial:event.target.checked});saveState();renderPrice();});
      $('price-reset').addEventListener('click',()=>{state.pricing={...Pricing.DEFAULTS};loadPricingControls();saveState();renderPrice();notify('가격 산정 단가를 예시 가정으로 되돌렸습니다.');});
    }
    function renderPrice(){
      if(!state.results){$('price-breakdown').innerHTML='';$('unit-delivery-price').textContent='산정 대기';return;}
      const p=Pricing.estimate(state.results,state.pricing,state.bomRows);
      const rows=[['재료비',p.material],['일반 작업비 (가공 제외)',p.generalWork],['가공비 (가공·비가공 포함)',p.machining],['납품 운송비',p.delivery],['간접비',p.overhead],['총원가',p.cost],['가산 이윤',p.profit],['천원 단위 조정',p.rounding]];
      $('price-breakdown').innerHTML=`<dl class="price-breakdown">${rows.map(([label,value])=>`<div><dt>${label}</dt><dd>${f(value)} 원/대</dd></div>`).join('')}</dl>`+(p.warnings.length?`<div class="price-warning">${p.warnings.map(esc).join('<br>')}</div>`:'');
      $('unit-delivery-price').textContent=p.unitPrice===null?'산정 불가':`${f(p.unitPrice)} 원/대`;
      $('price-scope').textContent=`${p.rates.includeMaterial?'재료 포함':'고객 사급 · 재료 제외'} · VAT 별도 · 1,000원 단위 올림`;
    }
    function normalizeHeader(value){ return String(value??'').replace(/[\n\r]/g,' ').replace(/[^A-Za-z0-9가-힣]/g,'').toUpperCase(); }
    function findColumn(headers, aliases){ const norm=aliases.map(normalizeHeader); return headers.findIndex(h=>norm.some(a=>h===a||(a.length>1&&h.includes(a)))); }
    function parseBomRows(rows){
      const headerIndex=rows.findIndex(row=>row.some(cell=>/PART\s*NO|품번|P\/N/i.test(String(cell))));
      if(headerIndex<0) throw new Error('BOM에서 품번 열을 찾지 못했습니다.');
      const headers=rows[headerIndex].map(normalizeHeader);
      const col={ partNo:findColumn(headers,['PARTNO','품번','PN']), material:findColumn(headers,['MATERIAL','MTL','재질']), thickness:findColumn(headers,['THICKNESS','THK','두께']), width:findColumn(headers,['WIDTH','폭']), length:findColumn(headers,['LENGTH','길이']), qty:findColumn(headers,['QTY','QUANTITY','수량']), weight:findColumn(headers,['WEIGHT','중량','NET']) };
      if(col.partNo<0) throw new Error('BOM 품번 열을 확인하지 못했습니다.');
      const cell=(row,key)=> col[key]>=0 ? row[col[key]] : '';
      return rows.slice(headerIndex+1).map((row,index)=>({ id:uid(), no:index+1, partNo:String(cell(row,'partNo')??'').trim(), material:String(cell(row,'material')??'-').trim(), thickness:n(cell(row,'thickness')), width:n(cell(row,'width')), length:n(cell(row,'length')), qty:n(cell(row,'qty'))||1, weight:n(cell(row,'weight')) })).filter(row=>/\d/.test(row.partNo)&& (row.qty>0||row.weight>0)).slice(0,1000);
    }
    async function importBom(file){
      if(!file) return;
      try {
        let rows=[];
        if(/\.csv$/i.test(file.name)) {
          const text=await file.text(); rows=text.split(/\r?\n/).filter(Boolean).map(line=>line.split(',').map(v=>v.trim()));
          state.bomRows=parseBomRows(rows);
        } else {
          const wb=XLSX.read(await file.arrayBuffer(),{type:'array'}); const candidates=[];
          for(const name of wb.SheetNames){ const sheetRows=XLSX.utils.sheet_to_json(wb.Sheets[name],{header:1,defval:''}); try { const found=parseBomRows(sheetRows); if(found.length)candidates.push(found); } catch{} }
          if(!candidates.length) throw new Error('검토 가능한 BOM 시트를 찾지 못했습니다.');
          state.bomRows=candidates.sort((a,b)=>b.length-a.length)[0];
        }
        state.bomName=file.name; invalidateReview(); renderBom(); notify(`${file.name} BOM ${state.bomRows.length}행을 불러왔습니다.`);
      } catch(error){ notify(error instanceof Error ? error.message : 'BOM을 불러오지 못했습니다.'); }
    }
    function makeDrawing(file,role){ return { id:uid(), role, name:file.name, qty:1, faceRough:0, faceFinish:0, holeRough:0, holeFinish:0, setup:0, depth:20 }; }
    function chooseAssembly(file){ if(!file)return; state.assembly=makeDrawing(file,'assembly'); if(!state.partNo){ const hit=file.name.replace(/\.[^.]+$/,'').match(/[A-Z]{0,5}\d{4,}[A-Z0-9-]*/i); if(hit){ state.partNo=hit[0]; $('part-no').value=hit[0]; } } if(!state.model){ state.model=file.name.replace(/\.[^.]+$/,'').replace(/[_-]+/g,' '); $('model').value=state.model; } invalidateReview(); renderDrawings(); }
    function addSubs(files){ const room=12-state.subDrawings.length; [...files].slice(0,room).forEach(file=>state.subDrawings.push(makeDrawing(file,'sub'))); invalidateReview(); renderDrawings(); if(files.length>room)notify('하위도면은 최대 12장까지 추가할 수 있습니다.'); }
    function allDrawings(){ return [state.assembly,...state.subDrawings].filter(Boolean); }
    function renderDrawings(){
      $('assembly-name').textContent=state.assembly ? state.assembly.name : 'PDF 또는 이미지 1장 선택';
      $('sub-list').innerHTML=state.subDrawings.map(d=>`<span class="chip">${esc(d.name)}<button type="button" data-remove-sub="${d.id}" aria-label="${esc(d.name)} 제거">×</button></span>`).join('');
      const drawings=allDrawings(); $('drawing-empty').style.display=drawings.length?'none':'block';
      $('drawing-list').innerHTML=drawings.map(d=>`<article class="drawing-row"><div><span class="role ${d.role==='sub'?'sub':''}">${d.role==='assembly'?'ASSY 대표 도면':'SUB 하위도면'}</span><h3>${esc(d.name)}</h3><p>수량과 면삭·Hole·세팅 값을 입력하면 J/K/L/M 작업행으로 반영됩니다.</p><div class="drawing-inputs"><label>전개 수량<input data-drawing="${d.id}" data-field="qty" type="number" min="1" value="${n(d.qty)||1}"></label><label>면삭 황삭<input data-drawing="${d.id}" data-field="faceRough" type="number" min="0" value="${n(d.faceRough)}"></label><label>면삭 정삭<input data-drawing="${d.id}" data-field="faceFinish" type="number" min="0" value="${n(d.faceFinish)}"></label><label>Hole 황삭<input data-drawing="${d.id}" data-field="holeRough" type="number" min="0" value="${n(d.holeRough)}"></label><label>Hole 정삭<input data-drawing="${d.id}" data-field="holeFinish" type="number" min="0" value="${n(d.holeFinish)}"></label><label>반전·세팅<input data-drawing="${d.id}" data-field="setup" type="number" min="0" value="${n(d.setup)}"></label><label>Hole 깊이 mm<input data-drawing="${d.id}" data-field="depth" type="number" min="1" value="${n(d.depth)||20}"></label></div></div>${d.role==='sub'?`<button class="delete" type="button" data-remove-sub="${d.id}" title="하위도면 제거">삭제</button>`:''}</article>`).join('');
      document.querySelectorAll('[data-remove-sub]').forEach(btn=>btn.addEventListener('click',()=>{state.subDrawings=state.subDrawings.filter(d=>d.id!==btn.dataset.removeSub);invalidateReview();renderDrawings();}));
      document.querySelectorAll('[data-drawing]').forEach(input=>input.addEventListener('input',()=>{const d=allDrawings().find(x=>x.id===input.dataset.drawing); if(d){ d[input.dataset.field]=n(input.value); invalidateReview(); }}));
    }
    function renderBom(){
      const rows=state.bomRows||[]; const total=rows.reduce((sum,row)=>sum+n(row.weight)*n(row.qty),0); $('bom-name').textContent=state.bomName ? `${state.bomName} · ${rows.length}행을 불러왔습니다.` : 'XLSX 또는 CSV를 선택하면 품번·재질·두께·폭·길이·수량·중량을 자동으로 찾습니다.';
      $('bom-summary').textContent=rows.length?`${rows.length}개 BOM 행 · 합계 ${f(total,1)} kg`:'BOM을 선택하거나 행을 직접 추가하세요.';
      $('bom-body').innerHTML=rows.length ? rows.map((row,index)=>`<tr><td>${index+1}</td><td><input data-bom="${row.id}" data-field="partNo" value="${esc(row.partNo)}"></td><td><input data-bom="${row.id}" data-field="material" value="${esc(row.material)}"></td><td><input data-bom="${row.id}" data-field="thickness" type="number" value="${n(row.thickness)}"></td><td><input data-bom="${row.id}" data-field="width" type="number" value="${n(row.width)}"></td><td><input data-bom="${row.id}" data-field="length" type="number" value="${n(row.length)}"></td><td><input data-bom="${row.id}" data-field="qty" type="number" value="${n(row.qty)}"></td><td><input data-bom="${row.id}" data-field="weight" type="number" value="${n(row.weight)}"></td><td>${f(n(row.weight)*n(row.qty),1)}</td><td class="no-print"><button class="row-delete" data-delete-bom="${row.id}" type="button">×</button></td></tr>`).join(''):'<tr><td colspan="10" class="empty">상세 BOM을 선택하거나 행을 직접 추가해 주세요.</td></tr>';
      document.querySelectorAll('[data-bom]').forEach(input=>{
        input.addEventListener('input',()=>{const row=state.bomRows.find(x=>x.id===input.dataset.bom);if(row){const field=input.dataset.field;row[field]=['partNo','material'].includes(field)?input.value:n(input.value);invalidateReview();}});
        input.addEventListener('change',()=>{renderBom();});
      });
      document.querySelectorAll('[data-delete-bom]').forEach(btn=>btn.addEventListener('click',()=>{state.bomRows=state.bomRows.filter(x=>x.id!==btn.dataset.deleteBom);invalidateReview();renderBom();}));
    }
    function addManualBom(){ const ids=['manual-part','manual-material','manual-thk','manual-width','manual-length','manual-qty','manual-weight']; const values=Object.fromEntries(ids.map(id=>[id,$(id).value])); if(!values['manual-part'].trim()){notify('품번을 입력해 주세요.');return;} state.bomRows.push({id:uid(),partNo:values['manual-part'].trim(),material:values['manual-material'].trim()||'-',thickness:n(values['manual-thk']),width:n(values['manual-width']),length:n(values['manual-length']),qty:n(values['manual-qty'])||1,weight:n(values['manual-weight'])});ids.forEach(id=>$(id).value='');invalidateReview();renderBom(); }
    function bomStats(){ const rows=state.bomRows||[]; return rows.reduce((s,row)=>{ const qty=n(row.qty)||1, weight=n(row.weight)*qty, area=(n(row.width)*n(row.length)*qty)/1e6; s.items+=qty;s.weight+=weight;s.area+=area;s.maxL=Math.max(s.maxL,n(row.length));s.maxW=Math.max(s.maxW,n(row.width));s.maxT=Math.max(s.maxT,n(row.thickness));return s;},{items:0,weight:0,area:0,maxL:0,maxW:0,maxT:0}); }
    function buildOperations(stats){
      const length=stats.maxL||600,width=stats.maxW||400,area=length*width; const ops=[]; const add=(drawing,label,category,count,feed,depth,cutting,toolChanges,basis)=>{if(!count)return;const j=round(cutting,1),k=toolChanges,l=5,m=round(j+k*l,1);ops.push({drawing:drawing.name,role:drawing.role,label,category,feed,depth,passes:1,locations:count,j,k,l,m,basis});};
      allDrawings().forEach(d=>{const multiplier=Math.max(1,n(d.qty)); const rough=n(d.faceRough)*multiplier, finish=n(d.faceFinish)*multiplier, hr=n(d.holeRough)*multiplier,hf=n(d.holeFinish)*multiplier, setup=n(d.setup)*multiplier,depth=n(d.depth)||20; if(rough){const path=(area/100)*rough;add(d,'면삭 황삭','가공',rough,200,5,(path/200),Math.ceil(rough/4),'면적÷커터폭÷F');} if(finish){const path=(area/100)*finish;add(d,'면삭 정삭','가공',finish,150,2,(path/150),Math.ceil(finish/4),'면적÷커터폭÷F');} if(hr)add(d,'Hole 황삭','가공',hr,80,depth,hr*((depth/80)*60+1.5),Math.ceil(hr/20),'개소×(깊이/F×60+여유)'); if(hf)add(d,'Hole 정삭','가공',hf,60,depth,hf*((depth/60)*60+1.1),Math.ceil(hf/20),'개소×(깊이/F×60+여유)'); if(setup)add(d,'제품 반전·재세팅','비가공',setup,0,0,setup*20,0,'도면별 입력 수량×20분'); }); return ops;
    }
    function compute(){
      updateBasics(false); const stats=bomStats(); const ops=buildOperations(stats); const machining=ops.filter(o=>o.category==='가공').reduce((s,o)=>s+o.m,0)/60; const nonMachining=ops.filter(o=>o.category==='비가공').reduce((s,o)=>s+o.m,0)/60;
      const baseWeld=round(stats.weight*.015+stats.items*.025,2); const robotEligible=state.annualQty>0&&baseWeld>2.6; const labor={ subFit:round(stats.items*.012+stats.weight*.0015,2), assemblyFit:round(stats.weight*.006+stats.items*.006,2), robotWeld:robotEligible?round(baseWeld*.65,2):0, manualWeld:robotEligible?round(baseWeld*.35,2):baseWeld, finishing:round(stats.weight*.005,2), machining:round(machining+nonMachining,2), painting:round(stats.area*.14,2), packing:round(stats.weight*.004+stats.items*.01,2) };
      const total=Object.values(labor).reduce((s,v)=>s+v,0); const annual=n(state.annualQty); const daily=(h)=>annual? h*annual/250/6.4:0; const equipment=[
        ['가접·조립 치구','가접·조립',Math.ceil((daily(labor.subFit)+daily(labor.assemblyFit))/2),70,'가접·조립 필요 인력 2명/치구'],
        ['용접로봇','로봇용접',robotEligible?Math.max(1,Math.ceil(daily(labor.robotWeld)/2)):0,373,robotEligible?'수동 용접 공수 2.6h/대 초과':'로봇 적용 기준 미충족'],
        ['포지셔너','용접',baseWeld>0?Math.max(1,Math.ceil((daily(labor.manualWeld)+daily(labor.robotWeld))/2)):0,30,'용접 필요 인력 기준'],
        ['가공 설비','Ass’y 가공',machining>0?Math.max(1,Math.ceil(daily(labor.machining))):0,300,'도면 명시 가공·비가공 시간 기준'],
        ['도장 부스','도장',labor.painting>0?Math.max(1,Math.ceil(daily(labor.painting)/2)):0,120,'도장 공수 2명/부스 기준'],
        ['포장 작업대','포장·납품',labor.packing>0?Math.max(1,Math.ceil(daily(labor.packing)/2)):0,15,'포장·납품 공수 2명/작업대 기준']
      ].map(([label,process,quantity,cost,note])=>({label,process,quantity,cost,note}));
      state.results={stats,ops,labor,total,annualHours:total*annual,fte:annual?total*annual/1920:0,equipment,machining,nonMachining,robotEligible}; renderResults(); saveState(); document.getElementById('review').scrollIntoView({behavior:'smooth',block:'start'}); notify('로컬 견적검토서를 산정했습니다.');
    }
    function renderResults(){
      const r=state.results; document.querySelectorAll('.result').forEach(el=>el.classList.toggle('visible',!!r)); $('banner-status').textContent=r?'검토 산정 완료':'자료 입력 대기'; if(!r){renderPrice();return;}
      const {stats,labor,total,annualHours,fte,equipment,ops,machining,nonMachining}=r;
      $('metrics').innerHTML=`<article class="metric hero"><span>검토 품번</span><strong>${esc(state.partNo||'신규 품번')}</strong><small>${esc(state.model||'모델명 미입력')} · ${allDrawings().length}개 도면 반영</small></article><article class="metric"><span>BOM 단품수</span><strong>${f(stats.items)}개</strong><small>${(state.bomRows||[]).length}개 BOM 행</small></article><article class="metric"><span>조립 중량</span><strong>${f(stats.weight,1)}kg</strong><small>입력 단중 × 수량</small></article><article class="metric"><span>제품당 공수</span><strong>${f(total,2)}h</strong><small>가공·비가공 포함</small></article><article class="metric"><span>필요 인원</span><strong>${f(fte,2)}명</strong><small>연간 ${f(state.annualQty)}대 기준</small></article>`;
      const laborRows=[['Sub 가접',labor.subFit,'BOM 부품수·중량'],['Ass’y 가접',labor.assemblyFit,'조립 중량'],['로봇용접',labor.robotWeld,r.robotEligible?'로봇 조건 적용':'미적용'],['수용접',labor.manualWeld,'중량·부품수'],['사상·교정',labor.finishing,'조립 중량'],['Ass’y 가공',labor.machining,'Ass’y·하위도면 명시 가공'],['도장',labor.painting,'BOM 표면적'],['포장·납품',labor.packing,'중량·부품수']];
      $('labor-table').innerHTML=laborRows.map(([name,h,basis])=>`<div class="labor-row"><strong>${name}</strong><span>${basis}</span><small>${f(n(h)*n(state.annualQty)/250/6.4,2)} 명/일</small><b>${f(h,2)} h</b></div>`).join('')+`<div class="labor-total"><span>제품당 총 공수</span><b>${f(total,2)} h</b></div><div style="margin-top:8px;color:#77837f;font-size:10px">연간 총 ${f(annualHours,1)} h · 1인 연 1,920h 기준 ${f(fte,2)}명</div>`;
      $('equipment-table').innerHTML=equipment.map(e=>`<div class="equipment-row"><div><strong>${e.label}</strong><small>${e.process} · ${e.note}</small></div><b>${f(e.quantity)}대</b><span>${e.quantity?`기준 ${f(e.cost)} 백만원/대`:'미적용'}</span></div>`).join('')+`<div class="labor-total"><span>추정 투자 합계</span><b>${f(equipment.reduce((s,e)=>s+e.quantity*e.cost,0))} 백만원</b></div>`;
      $('op-summary').innerHTML=`<div><span>가공 시간 (Q)</span><b>${f(machining,2)} h</b></div><div><span>비가공 시간 (R)</span><b>${f(nonMachining,2)} h</b></div><div><span>작업행</span><b>${f(ops.length)} 건</b></div>`;
      $('ops-body').innerHTML=ops.length?ops.map((o,i)=>`<tr><td>${i+1}</td><td>${esc(o.drawing)}</td><td>${o.label}</td><td>${o.category}</td><td>${o.feed?f(o.feed):'-'}</td><td>${o.depth?f(o.depth):'-'}</td><td>${o.passes}</td><td>${o.locations}</td><td>${f(o.j,1)}</td><td>${o.k}</td><td>${o.l}</td><td><b>${f(o.m,1)}</b></td></tr>`).join(''):'<tr><td colspan="12" class="empty">도면별 면삭·Hole·세팅 수량을 입력하면 가공 작업행이 생성됩니다.</td></tr>';
      renderPrice();
    }
    function downloadXlsx(){ const r=state.results; if(!r){notify('먼저 견적검토서를 산정해 주세요.');return;} const price=Pricing.estimate(r,state.pricing,state.bomRows); const wb=XLSX.utils.book_new(); const summary=[['티시테크 제작 견적검토 · 로컬 단독 실행본'],['품번',state.partNo],['모델',state.model],['연간 생산량',state.annualQty],[],['지표','값'],['BOM 단품수',r.stats.items],['조립 중량(kg)',r.stats.weight],['제품당 총공수(h)',r.total],['연간 필요 인원(FTE)',r.fte],['가공 시간 Q(h)',r.machining],['비가공 시간 R(h)',r.nonMachining],['예측 대당 납품 가격 (원/대 · VAT 별도)',price.unitPrice??'산정 불가'],['가격 산정 조건',price.rates.includeMaterial?'재료 포함':'고객 사급 · 재료 제외'],['가격 주의','기본 단가는 예시 가정이며 실제 시세·확정 견적이 아닙니다.']]; XLSX.utils.book_append_sheet(wb,XLSX.utils.aoa_to_sheet(summary),'요약');
      XLSX.utils.book_append_sheet(wb,XLSX.utils.json_to_sheet((state.bomRows||[]).map((x,i)=>({'No.':i+1,'품번':x.partNo,'재질':x.material,'두께(mm)':x.thickness,'폭(mm)':x.width,'길이(mm)':x.length,'수량':x.qty,'단중(kg)':x.weight,'총중량(kg)':round(x.weight*x.qty,2)}))),'BOM');
      const mach=[['No.','도면','작업','분류','F','G','H','I','J','K','L','M','산정근거']]; r.ops.forEach((o,i)=>mach.push([i+1,o.drawing,o.label,o.category,o.feed,o.depth,o.passes,o.locations,o.j,o.k,o.l,{f:`J${i+2}+K${i+2}*L${i+2}`},o.basis])); mach.push([]);mach.push(['','','','','','','','','','','','','']); const ms=XLSX.utils.aoa_to_sheet(mach); const end=Math.max(2,r.ops.length+1); ms['Q5']={t:'n',f:`SUMIF(D2:D${end},"가공",M2:M${end})/60`};ms['P5']={t:'s',v:'가공 시간 Q(h)'};ms['R5']={t:'n',f:`SUMIF(D2:D${end},"비가공",M2:M${end})/60`};ms['S5']={t:'s',v:'비가공 시간 R(h)'}; XLSX.utils.book_append_sheet(wb,ms,'가공 산출');
      XLSX.utils.book_append_sheet(wb,XLSX.utils.json_to_sheet(r.equipment.map(e=>({'설비':e.label,'연결 공정':e.process,'수량(대)':e.quantity,'기준 단가(백만원)':e.cost,'산정 근거':e.note}))), '설비 구성');
      XLSX.utils.book_append_sheet(wb,Pricing.worksheet(XLSX,price,state.partNo),'납품 가격');
      wb.Sheets['요약'].B13={t:price.unitPrice===null?'s':'n',f:"'납품 가격'!B29",v:price.unitPrice??'산정 불가',z:'#,##0'};
      XLSX.writeFile(wb,`${(state.partNo||'TC_QUOTE').replace(/[^A-Za-z0-9가-힣_-]/g,'_')}_견적검토_로컬.xlsx`); notify('XLSX 검토서를 다운로드했습니다.'); }
    function clearAll(){ if(!confirm('이 브라우저에 저장된 견적검토 데이터를 초기화할까요?'))return; state=structuredClone(DEFAULT);localStorage.removeItem(STORAGE_KEY);loadBasics();loadPricingControls();renderDrawings();renderBom();renderResults();notify('로컬 데이터를 초기화했습니다.'); }
    function init(){
      loadBasics();bindPricing();renderDrawings();renderBom();renderResults();bindBasics();
      $('logo-refresh').addEventListener('click',()=>location.reload());$('assembly-file').addEventListener('change',e=>chooseAssembly(e.target.files[0]));$('sub-files').addEventListener('change',e=>addSubs(e.target.files));$('bom-file').addEventListener('change',e=>importBom(e.target.files[0]));$('add-bom').addEventListener('click',addManualBom);$('calculate').addEventListener('click',compute);$('clear-all').addEventListener('click',clearAll);$('download-xlsx').addEventListener('click',downloadXlsx);$('print-review').addEventListener('click',()=>window.print());
    }
    init();
  })();
  </script>
</body>
</html>
'''

html = html.replace('__LOGO_DATA__', logo_data).replace('__XLSX_BUNDLE__', xlsx_bundle).replace('__PRICING_BUNDLE__', pricing_bundle)
out_path.write_text(html, encoding='utf-8')
print(f'Wrote {out_path} ({out_path.stat().st_size} bytes)')
