if (!document.getElementById('us-inline-css')) $('head').append('<style id="us-inline-css">' + ".us-wrap{display:flex;flex-direction:column;gap:10px;padding:10px;background:#F8FAFC;min-height:82vh;font-family:inherit;}\n.us-top-hdr{display:flex;justify-content:space-between;align-items:center;background:#fff;padding:8px 12px;border:1px solid #E2E8F0;border-radius:8px;}\n.us-group{display:flex;align-items:center;gap:8px;}\n.us-grid-panel{background:#fff;border:1px solid #E2E8F0;border-radius:8px;overflow:hidden;}\n.us-timeline-scroll{overflow-x:auto;position:relative;}\n.us-timeline-top,.us-grid-row{display:flex;min-width:980px;border-bottom:1px solid #E2E8F0;}\n.us-sticky-col{box-sizing:border-box;width:175px;min-width:175px;position:sticky;left:0;background:#fff;z-index:4;border-right:1px solid #CBD5E1;padding:6px 10px;}\n.us-col-hdr{min-width:0;box-sizing:border-box;background:#F8FAFC;font-weight:700;font-size:12px;text-align:center;padding:4px 2px;border-right:1px solid #F1F5F9;}\n.us-subbar{font-size:10px;font-weight:500;color:#64748B;margin-top:2px;}\n.us-timeline-head{flex:1;}\n.us-crew-cell{display:flex;align-items:center;gap:8px;min-height:52px;}\n.us-avatar{width:28px;height:28px;border-radius:50%;background:#1E293B;color:#fff;font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center;flex-shrink:0;}\n.us-crew-name{font-size:12px;font-weight:600;color:#0F172A;line-height:1.2;}\n.us-crew-meta{font-size:11px;color:#64748B;}\n.us-day-track{flex:1;min-height:52px;}\n.us-bg-slot{min-width:0;box-sizing:border-box;grid-row:1/-1;border-right:1px solid #F1F5F9;min-height:52px;}\n.us-today-col{background:#EFF6FF;}\n.us-weekend-col{background:#F1F5F9;}\n.us-now-line{position:absolute;top:0;bottom:0;width:0;border-left:1px solid rgba(220,38,38,0.75);z-index:12;pointer-events:none;}.us-wrap{height:calc(100vh - 4px)!important;padding-bottom:2px!important;min-height:0!important;display:flex!important;flex-direction:column!important;}.us-day-stack{display:flex;flex-direction:row;align-items:stretch;gap:2px;padding:3px 2px;min-width:0;z-index:2;}.us-day-stack .us-task-card{flex:1 1 0;min-width:0;margin:0!important;padding:4px 5px!important;display:flex;flex-direction:column;justify-content:center;}.us-grid-panel{flex:1 1 auto!important;min-height:0!important;display:flex!important;flex-direction:column!important;}.us-timeline-scroll{flex:1 1 auto!important;min-height:0!important;overflow-x:auto!important;overflow-y:auto!important;display:flex!important;flex-direction:column!important;}.us-lanes-body{flex:1 1 auto!important;}.us-status-bar{margin-top:auto!important;flex-shrink:0!important;border-top:1px solid #E2E8F0!important;background:#F8FAFC!important;z-index:20!important;}\n.us-task-card{min-width:0;border-radius:6px;padding:4px 7px;font-size:11px;cursor:pointer;border-left:3px solid #2563EB;background:#DBEAFE;color:#1E3A8A;box-shadow:0 1px 2px rgba(0,0,0,.06);overflow:hidden;}\n.us-stream-Build{background:#FEF3C7;border-left-color:#D97706;color:#78350F;}\n.us-stream-Install{background:#DCFCE7;border-left-color:#16A34A;color:#14532D;}\n.us-stream-Maintain{background:#FCE7F3;border-left-color:#DB2777;color:#831843;}\n.us-stream-Rent{background:#CCFBF1;border-left-color:#0D9488;color:#134E4A;}\n.us-task-completed{opacity:.65;text-decoration:line-through;}\n.us-task-awaiting{background:#FEF3C7!important;border:1.5px dashed #D97706!important;border-left:4px solid #D97706!important;color:#92400E!important;}\n.us-task-tentative{opacity:.88;border:2px dotted #0D9488!important;background:#F0FDFA!important;color:#115E59!important;}.us-task-overdue{border:1.5px solid #DC2626!important;border-left:4px solid #DC2626!important;}.us-30d-cell{display:flex;align-items:center;justify-content:center;gap:3px;height:100%;min-height:46px;cursor:pointer;z-index:2;border-radius:4px;}.us-30d-cell:hover{background:rgba(37,99,235,0.08);}.us-30d-dot{width:8px;height:8px;border-radius:50%;display:inline-block;}.us-travel-spacer{position:absolute;top:7px;bottom:7px;background:repeating-linear-gradient(45deg,#F1F5F9,#F1F5F9 4px,#CBD5E1 4px,#CBD5E1 8px);border:1px solid #94A3B8;border-radius:4px;display:flex;align-items:center;justify-content:center;pointer-events:none;z-index:3;overflow:hidden;}.us-travel-lbl{background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;padding:0 4px;font-size:9px;font-weight:700;color:#475569;line-height:1.2;white-space:nowrap;}.us-soft-start{position:absolute;top:5px;bottom:5px;background:rgba(59,130,246,0.08);border:1.5px dashed #3B82F6;border-right:none;border-radius:5px 0 0 5px;font-size:9px;font-weight:700;color:#1D4ED8;display:flex;align-items:center;justify-content:center;pointer-events:none;z-index:1;}.us-soft-finish{position:absolute;top:5px;bottom:5px;background:rgba(59,130,246,0.08);border:1.5px dashed #3B82F6;border-left:none;border-radius:0 5px 5px 0;font-size:9px;font-weight:700;color:#1D4ED8;display:flex;align-items:center;justify-content:center;pointer-events:none;z-index:1;}.us-warn-pill{background:#FEF2F2;border:1px solid #DC2626;color:#B91C1C;border-radius:3px;padding:0 3px;font-size:9px;font-weight:700;margin-left:3px;}\n.us-act-pill{background:rgba(15,23,42,.12);padding:1px 4px;border-radius:3px;font-size:9px;font-weight:700;}\n.us-card-l2{font-size:10px;opacity:.85;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}\n.us-status-bar{display:flex;justify-content:space-between;align-items:center;padding:6px 12px;background:#F8FAFC;font-size:12px;}\n.us-pg-nav,.us-quick-chips{display:flex;align-items:center;gap:4px;}\n.us-pg-btn{border:1px solid #CBD5E1;background:#fff;border-radius:4px;padding:1px 6px;cursor:pointer;}\n.us-pg-input{width:38px;text-align:center;border:1px solid #CBD5E1;border-radius:4px;padding:1px;}\n.us-unassigned-tray{background:#fff;border:1px solid #E2E8F0;border-radius:8px;padding:10px 12px;}\n.us-tray-hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;}\n.us-tray-cards{display:flex;flex-wrap:wrap;gap:8px;}\n.us-unass-card{border:1px solid #CBD5E1;border-left:4px solid #0D9488;border-radius:6px;padding:6px 10px;background:#F8FAFC;cursor:grab;min-width:210px;}\n.us-inspector{background:#fff;border:1px solid #CBD5E1;border-radius:8px;padding:10px 14px;}\n.us-insp-top{display:flex;justify-content:space-between;align-items:center;}" + '</style>');
if (!document.getElementById('us-window-pin-css')) {
  $('head').append('<style id="us-window-pin-css">.us-window-pin-range{position:absolute;height:3px;border-radius:2px;pointer-events:none;z-index:5;}.us-window-pin-range.us-window-start-pin{top:1px;background:#2563EB;color:#2563EB;}.us-window-pin-range.us-window-finish-pin{bottom:1px;background:#D97706;color:#D97706;}.us-window-pin-range i{position:absolute;top:-3px;height:9px;border-left:1px solid currentColor;}.us-window-pin-range .us-window-expected-pin{top:-4px;height:11px;border-left:2px solid #0F172A;}</style>');
}

frappe.pages['unified-scheduler'].on_page_load = function(wrapper) {
  const tvMode = new URLSearchParams(window.location.search).get('tv') === '1' ? 1 : 0;
  const page = frappe.ui.make_app_page({ parent: wrapper, title: 'Unified Scheduler', single_column: true });
  $(wrapper).find('.page-head').hide();

  const state = {
    tvMode,
    horizon: 2,
    startDate: frappe.datetime.get_today(),
    zoneFilter: 'All',
    enabledStreams: new Set(['Build', 'Install', 'Maintain', 'Rent']),
    pageIdx: 0,
    pageSize: 50,
    showWindowPins: tvMode ? false : localStorage.getItem('us_show_window_pins') !== '0',
    selectedTask: null,
    selectedIds: new Set(),
    showTray: true,
    data: { resources: [], tasks: [], unassigned: [] }
  };

  const $root = $(`<div class="us-wrap ${tvMode ? 'us-tv' : ''}">
    <div class="us-top-hdr">
      <div class="us-group">
        <select class="form-control input-xs us-zone-sel" style="width:130px;font-weight:600;"><option value="All">All Zones</option></select>
        <div class="btn-group">
          <button class="btn btn-xs btn-default us-nav-prev">&lt;</button>
          <button class="btn btn-xs btn-default us-nav-today">Today</button>
          <button class="btn btn-xs btn-default us-nav-next">&gt;</button>
        </div>
      </div>
      <div class="us-group">
        <div class="btn-group us-hz-grp">
          <button class="btn btn-xs btn-default" data-hz="1">1D</button>
          <button class="btn btn-xs btn-primary" data-hz="2">2D</button>
          <button class="btn btn-xs btn-default" data-hz="7">7D</button>
          <button class="btn btn-xs btn-default" data-hz="30">30D</button>
        </div>
        <button class="btn btn-xs btn-default us-window-pin-toggle" title="Show earliest, expected, and latest task start/finish windows">Window Pins</button>
      </div>
    </div>
    <div class="us-grid-panel">
      <div class="us-timeline-scroll">
        <div class="us-timeline-top">
          <div class="us-sticky-col us-col-hdr">Crew (<span class="us-crew-cnt">0</span>)<div class="us-subbar">Worker</div></div>
          <div class="us-timeline-head"></div>
        </div>
        <div class="us-lanes-body"></div>
      </div>
      <div class="us-status-bar">
        <div class="us-pg-nav">
          <button class="us-pg-btn us-pg-first">|&lt;</button>
          <button class="us-pg-btn us-pg-prev">&lt;</button>
          <span class="us-pg-sep">Page</span>
          <input class="us-pg-input" type="number" min="1" value="1" />
          <span class="us-pg-sep us-pg-tot">of 1</span>
          <button class="us-pg-btn us-pg-next">&gt;</button>
          <button class="us-pg-btn us-pg-last">&gt;|</button>
          <button class="us-pg-btn us-refresh" title="Refresh">↻</button>
          <span class="us-page-info" style="margin-left:6px;">0</span>
        </div>
        <div class="us-quick-chips">
          <button class="btn btn-xs btn-default us-chip-unass">☰ Unallocated (<span class="us-unass-cnt">0</span>)</button>
          <button class="btn btn-xs btn-default us-chip-streams">⚙ Streams</button>
          <button type="button" class="btn btn-xs btn-default us-tv-toggle">${tvMode ? "✕ Exit TV Mode" : "📺 TV Mode"}</button>
        </div>
      </div>
    </div>
    <div class="us-unassigned-tray">
      <div class="us-tray-hdr">
        <div style="display:flex;align-items:center;gap:8px;">
          <strong>Unallocated Tasks (<span class="us-unass-cnt">0</span>)</strong>
          <button class="btn btn-xs btn-default us-sel-all">Select All</button>
          <button class="btn btn-xs btn-primary us-auto-sched">⚡ Auto-Schedule</button>
        </div>
        <span style="color:#64748B;font-size:11px;">Drag onto any crew row above or select &amp; click Auto-Schedule</span>
      </div>
      <div class="us-tray-cards"></div>
    </div>
    <div class="us-inspector" style="display:none;"></div>
  </div>`).appendTo(page.main);
  function cleanText(v) { return String(v || '').replace(/&amp;/g, '&').trim(); }
  const taskCodeAliases = { 'FABRICATION': 'FAB', 'INSTALL': 'INS', 'INSTALLATION': 'INS', 'MAINTENANCE': 'MNT', 'PREP': 'PR', 'PREPARATION': 'PR', 'DELIVERY': 'DEL', 'PICKUP': 'PCK', 'PICK-UP': 'PCK', 'CHECK-IN': 'CI', 'CHECKIN': 'CI' };
  const defaultTaskCodeMappings = {
    'FAB': { work_stream: 'Build', badge_label: 'FAB' },
    'INS': { work_stream: 'Install', badge_label: 'INS' },
    'MNT': { work_stream: 'Maintain', badge_label: 'MNT' },
    'DEL': { work_stream: 'Rent', badge_label: 'DEL' },
    'PCK': { work_stream: 'Rent', badge_label: 'PCK' },
    'PR': { work_stream: 'Build', badge_label: 'PR' },
    'CI': { work_stream: 'Rent', badge_label: 'CI' }
  };
  function resolveTaskCode(code) {
    const normalized = taskCodeAliases[String(code || '').toUpperCase()] || String(code || '').toUpperCase();
    const configured = state.data.task_code_mappings || [];
    const row = configured.find(item => item.task_code === normalized);
    return row || defaultTaskCodeMappings[normalized] || null;
  }
  function formatCardMeta(t) {
    const raw = cleanText(t.subject);
    const subject = raw.replace(/^\[DEMO\]\s*/i, '');
    const m = subject.match(/^\[(?:TENTATIVE\s+)?([A-Z\-]+)(?:\s*-\s*AWAITING RETURN)?(?:\s+(\d\/\d))?\]\s*(?:(RES-[\w-]+)\s*(?:\u00b7|-)\s*)?(.+)$/i);
    if (m) {
      const taskCode = t.task_code || taskCodeAliases[m[1].toUpperCase()] || m[1].toUpperCase();
      const mapping = resolveTaskCode(taskCode);
      const base = (mapping && mapping.badge_label) || taskCode.slice(0, 3);
      const isTent = /^\[TENTATIVE/i.test(subject), isAwait = /AWAITING RETURN/i.test(subject); const badgeCode = (isTent ? 'QUO ' : '') + (m[2] ? `${base} ${m[2]}` : base) + (isAwait ? ' · AWAIT' : '');
      const title = m[4].trim().replace(/^\[DEMO\]\s*/i, '').replace(/\(Arrive\s+/i, '(Load & Travel -> Arrive ');
      const trk = /Truck 1/i.test(raw) ? '🚚 Truck 1' : ''; const rid = state.tvMode ? '' : (m[3] || t.project || 'rental').toLowerCase(); return { title: title.replace(/\s*\([^)]*Truck 1[^)]*\)/i, '').replace(/\s*·\s*Truck 1/i, ''), actCode: badgeCode, subId: [rid, trk].filter(Boolean).join(' · ') };
    }
    const mapping = resolveTaskCode(t.task_code);
    const wsMap = { 'Install': 'INS', 'Build': 'FAB', 'Maintain': 'MNT', 'Rent': 'RNT' };
    return { title: raw, actCode: (mapping && mapping.badge_label) || wsMap[t.work_stream] || '', subId: (t.project || t.service_zone || 'general').toLowerCase() };
  }
  function windowPinHtml(t, date, firstCol, colPct) {
    if (!state.showWindowPins || state.horizon > 2 || firstCol < 0) return '';
    const pairs = [
      ['start', t.earliest_start_dt, t.expected_start_dt, t.latest_start_dt],
      ['finish', t.earliest_finish_dt, t.expected_finish_dt, t.latest_finish_dt]
    ];
    return pairs.map(([kind, earliest, expected, latest]) => {
      if (![earliest, expected, latest].every(value => value && value.slice(0, 10) === date)) return '';
      const hour = value => parseInt(value.slice(11, 13), 10) + parseInt(value.slice(14, 16) || '0', 10) / 60;
      const low = Math.max(6, hour(earliest)), high = Math.min(18, hour(latest));
      if (high < low) return '';
      const expectedHour = Math.max(low, Math.min(high, hour(expected)));
      const left = (firstCol + low - 6) * colPct, width = Math.max(0.15, (high - low) * colPct);
      const expectedLeft = high === low ? 50 : ((expectedHour - low) / (high - low)) * 100;
      const title = `${kind === 'start' ? 'Start' : 'Finish'} window: ${earliest.slice(11, 16)} / ${expected.slice(11, 16)} / ${latest.slice(11, 16)} (earliest / expected / latest)`;
      return `<div class="us-window-pin-range us-window-${kind}-pin" title="${frappe.utils.escape_html(title)}" style="left:${left.toFixed(2)}%;width:${width.toFixed(2)}%;"><i style="left:0;"></i><i class="us-window-expected-pin" style="left:${expectedLeft.toFixed(2)}%;"></i><i style="right:0;"></i></div>`;
    }).join('');
  }
  function syncWindowPinButton() {
    $root.find('.us-window-pin-toggle')
      .toggleClass('btn-primary', state.showWindowPins)
      .toggleClass('btn-default', !state.showWindowPins)
      .text(state.showWindowPins ? 'Window Pins: On' : 'Window Pins: Off');
  }
  function filterTasks(list) {
    return (list || []).filter(t => state.enabledStreams.has(t.work_stream) && (state.zoneFilter === 'All' || (t.service_zone || '') === state.zoneFilter));
  }
  function buildCols() {
    const cols = [];
    let d = 0, added = 0; while (added < state.horizon) {
      const dt = frappe.datetime.add_days(state.startDate, d++);
      added++;
      const lbl = frappe.datetime.str_to_obj(dt).toLocaleDateString('en-AU', { weekday: 'short', day: 'numeric', month: 'short' });
      if (state.horizon <= 2) {
        for (let h = 6; h < 18; h++) {
          const subLbl = h === 12 ? '12p' : (h > 12 ? `${h - 12}p` : `${h}a`);
          cols.push({ date: dt, hour: h, dayLbl: lbl, subLbl, isDayStart: h === 6, isWknd: false });
        }
      } else {
        const dow = frappe.datetime.str_to_obj(dt).getDay(), isWknd = (dow === 0 || dow === 6); cols.push({ date: dt, hour: null, dayLbl: lbl, subLbl: dt.slice(8, 10), isDayStart: true, isWknd });
      }
    }
    return cols;
  }
  
function syncTvModeUI() {
  $root.toggleClass('us-tv', !!state.tvMode);
  $root.find('.us-tv-toggle').text(state.tvMode ? '✕ Exit TV Mode' : '📺 TV Mode');
  if (state.tvMode) {
    if (!document.getElementById('us-tv-css')) {
      $('head').append('<style id="us-tv-css">body.us-tv-active .body-sidebar-wrapper,body.us-tv-active .body-sidebar-container,body.us-tv-active .app-sidebar,body.us-tv-active .desk-sidebar,body.us-tv-active .sidebar-wrapper,body.us-tv-active aside,body.us-tv-active .layout-side-section,body.us-tv-active header.navbar,body.us-tv-active .navbar,body.us-tv-active .page-head{display:none!important;width:0!important;}body.us-tv-active .main-section,body.us-tv-active .layout-main-section-wrapper,body.us-tv-active .layout-main-section,body.us-tv-active .page-container,body.us-tv-active .container{margin-left:0!important;padding-left:0!important;max-width:100%!important;width:100%!important;}.us-tv.us-wrap{min-height:98vh!important;}.us-tv .us-footer-pager{display:none!important;}.us-tv .us-crew-name{font-size:15px!important;}.us-tv .us-crew-meta{font-size:13px!important;}.us-tv .us-task-card{font-size:14px!important;padding:5px 8px!important;}.us-tv .us-act-pill{font-size:12px!important;}.us-tv .us-card-l2{font-size:12px!important;font-weight:600!important;}.us-tv .us-grid-row{min-height:66px!important;}</style>');
    }
    $('body').addClass('us-tv-active');
  } else {
    $('body').removeClass('us-tv-active');
  }
}
syncTvModeUI();
  syncWindowPinButton();
  if (!window._usNowTimer) window._usNowTimer = setInterval(() => { if (state.horizon <= 2) render(); }, 60000);

  function render() {
    const cols = buildCols(), today = frappe.datetime.get_today(), nowHr = new Date().getHours() + new Date().getMinutes() / 60;
    const $head = $root.find('.us-timeline-head').empty().css({ display: 'grid', gridTemplateColumns: `repeat(${cols.length}, 1fr)` });
    if (state.horizon <= 2) {
      for (let d = 0; d < state.horizon; d++) {
        const dc = cols[d * 12];
        $head.append(`<div class="us-col-hdr ${dc.isWknd ? 'us-weekend-col' : (dc.date === today ? 'us-today-col' : '')}" style="grid-column:span 12;border-left:2px solid #94A3B8;padding:3px 6px;font-size:11px;font-weight:700;">${dc.dayLbl}</div>`);
      }
    }
    cols.forEach((c, idx) => $head.append(`<div class="us-col-hdr ${c.isWknd ? 'us-weekend-col' : (c.date === today ? 'us-today-col' : '')}" style="${c.isDayStart ? 'border-left:2px solid #94A3B8;' : ''}">${state.horizon > 2 ? `<div style="font-size:${state.horizon > 7 ? '10px' : '11px'};font-weight:700;white-space:nowrap;">${state.horizon > 7 ? c.dayLbl.slice(0, 3) : c.dayLbl}</div>` : ''}<div class="us-subbar" style="${state.horizon <= 2 ? 'text-align:left;overflow:visible;' : ''}">${state.horizon <= 2 ? `<span style="display:inline-block;${idx > 0 ? 'transform:translateX(-50%);' : 'padding-left:2px;'}">${c.subLbl}</span>` : c.subLbl}</div></div>`));
    if (state.horizon <= 2) {
      if (state.showNowLine === undefined) state.showNowLine = localStorage.getItem('us_show_now_line') !== '0';
      const effHr = (nowHr >= 6 && nowHr < 18) ? nowHr : 10.5, targetDt = cols.some(c => c.date === today) ? today : (cols[0] && cols[0].date), nowIdx = cols.findIndex(c => c.date === targetDt && c.hour === Math.floor(effHr));
      if (nowIdx >= 0) {
        const $targetCell = $head.children('.us-col-hdr').slice(-cols.length).eq(nowIdx).css({ position: 'relative', overflow: 'visible' });
        const fillCol = state.showNowLine ? '#DC2626' : '#94A3B8';
        $(`<div class="us-now-tri" title="Toggle Current Time Line" style="position:absolute;bottom:-1px;left:${(effHr % 1) * 100}%;transform:translateX(-50%);width:12px;height:9px;z-index:99;cursor:pointer;pointer-events:auto;line-height:0;"><svg width="12" height="9" viewBox="0 0 12 9"><polygon points="0,0 12,0 6,9" fill="${fillCol}"/></svg></div>`)
          .on('click', (e) => { e.stopPropagation(); state.showNowLine = !state.showNowLine; localStorage.setItem('us_show_now_line', state.showNowLine ? '1' : '0'); render(); })
          .appendTo($targetCell);
      }
    }
    const schedAll = filterTasks(state.data.tasks);
    const visDates = new Set(cols.map(c => c.date)); const allRes = state.tvMode ? (state.data.resources || []).filter(r => schedAll.some(t => t.assigned_employee === r.name && visDates.has((t.scheduled_start_dt || '').slice(0, 10)))) : (state.data.resources || []), totalPages = Math.max(1, Math.ceil(allRes.length / state.pageSize));
    if (state.pageIdx >= totalPages) state.pageIdx = totalPages - 1;
    const pStart = state.pageIdx * state.pageSize, visRes = allRes.slice(pStart, pStart + state.pageSize), visIds = new Set(visRes.map(r => r.name));
    $root.find('.us-crew-cnt').text(allRes.length);
    const sched = filterTasks(state.data.tasks), visRows = 12, scrollPgs = Math.max(1, Math.ceil(allRes.length / visRows));
    const syncScrollPg = () => {
      const $sc = $root.find('.us-timeline-scroll'), el = $sc[0], st = $sc.scrollTop() || 0;
      const atBot = el && (st + el.clientHeight >= el.scrollHeight - 24) && scrollPgs > 1;
      const curPg = atBot ? scrollPgs : Math.min(scrollPgs, Math.floor((st + 80) / (visRows * 52)) + 1);
      const r1 = (curPg - 1) * visRows + 1, r2 = Math.min(allRes.length, curPg * visRows);
      $root.find('.us-pg-input').val(curPg).attr('max', scrollPgs);
      $root.find('.us-pg-tot').text(`of ${scrollPgs}`);
      $root.find('.us-page-info').text(allRes.length ? `${r1} - ${r2} of ${allRes.length}` : '0');
      $root.find('.us-pg-first, .us-pg-prev').prop('disabled', curPg <= 1);
      $root.find('.us-pg-next, .us-pg-last').prop('disabled', curPg >= scrollPgs);
    };
    $root.find('.us-timeline-scroll').off('scroll.pg').on('scroll.pg', syncScrollPg);
    setTimeout(syncScrollPg, 30);
    const $body = $root.find('.us-lanes-body').empty().css({ paddingBottom: '18px' });
    visRes.forEach(emp => {
      const empTasks = sched.filter(t => t.assigned_employee === emp.name);
      const firmHrs = empTasks.filter(t => !/^\[TENTATIVE/i.test(t.subject || '')).reduce((s, t) => s + (parseFloat(t.budgeted_hours) || 2), 0);
      const tentHrs = empTasks.filter(t => /^\[TENTATIVE/i.test(t.subject || '')).reduce((s, t) => s + (parseFloat(t.budgeted_hours) || 2), 0);
      const hrs = tentHrs > 0 ? `${firmHrs}h + ${tentHrs}h tentative` : `${firmHrs}h`;
      const ini = (emp.employee_name || 'U').split(' ').map(x => x[0]).join('').slice(0, 2).toUpperCase();
      const $row = $(`<div class="us-grid-row" data-emp="${emp.name}"><div class="us-sticky-col us-crew-cell"><div class="us-avatar">${ini}</div><div><div class="us-crew-name">${frappe.utils.escape_html(emp.employee_name)}</div><div class="us-crew-meta">${hrs}</div></div></div><div class="us-day-track" style="display:grid;grid-template-columns:repeat(${cols.length}, 1fr);position:relative;"></div></div>`);
      const $track = $row.find('.us-day-track');
      cols.forEach((c, idx) => $track.append(`<div class="us-bg-slot ${c.isWknd ? 'us-weekend-col' : (c.date === today ? 'us-today-col' : '')}" data-date="${c.date}" data-hour="${c.hour ?? 8}" style="grid-column:${idx + 1};grid-row:1 / -1;${c.isDayStart ? 'border-left:2px solid #94A3B8;' : ''}"></div>`));
      if (state.horizon <= 2 && state.showNowLine) {
        const effHr = (nowHr >= 6 && nowHr < 18) ? nowHr : 10.5, targetDt = cols.some(c => c.date === today) ? today : (cols[0] && cols[0].date); const nowIdx = cols.findIndex(c => c.date === targetDt && c.hour === Math.floor(effHr));
        if (nowIdx >= 0) $track.append(`<div class="us-now-line" style="left:${((nowIdx + (effHr % 1)) / cols.length) * 100}%;"></div>`);
      }
      const dayStacks = {}, dayTasks30 = {}, sortedEmp = [...empTasks].sort((a, b) => (a.scheduled_start_dt || '').localeCompare(b.scheduled_start_dt || '')); sortedEmp.forEach((t, tIdx) => {
        const sDt = t.scheduled_start_dt || '', eDt = t.scheduled_end_dt || '', effDate = t.is_overdue ? today : sDt.slice(0, 10);
        const sh = parseInt(sDt.slice(11, 13) || '8', 10), eh = eDt ? parseInt(eDt.slice(11, 13), 10) + (parseInt(eDt.slice(14, 16) || '0', 10) > 0 ? 1 : 0) : sh + 2;
        const cStart = state.horizon <= 2 ? cols.findIndex(c => c.date === effDate && c.hour === Math.max(6, Math.min(17, sh))) : cols.findIndex(c => c.date === effDate);
        if (cStart < 0) return;
        const meta = formatCardMeta(t), tip = `${t.is_overdue ? 'LATE ? ' : ''}${meta.actCode ? '[' + meta.actCode + '] ' : ''}${meta.title} (${sDt.slice(0, 16)} - ${eDt.slice(11, 16)})`;
        if (state.horizon > 7) { (dayTasks30[cStart] = dayTasks30[cStart] || []).push({ t, tip, dt: effDate }); return; }
        const cSpan = state.horizon <= 2 ? Math.max(1, Math.min(cols.length - cStart, eh - Math.max(6, sh))) : 1, isNarrow2D = (state.horizon === 2 && cSpan === 1);
        const bdg = (t.is_overdue ? '<span class="us-act-pill" style="background:#DC2626;color:#fff;">LATE</span> ' : '') + (meta.actCode ? `<span class="us-act-pill">${frappe.utils.escape_html(meta.actCode)}</span> ` : '');
        const bodyHtml = isNarrow2D ? `<div style="font-weight:700;text-align:center;font-size:10px;line-height:1.2;">${frappe.utils.escape_html(meta.actCode || meta.title.slice(0,4))}</div>` : `<div style="white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:600;">${bdg}${frappe.utils.escape_html(meta.title)}</div><div class="us-card-l2">${frappe.utils.escape_html(meta.subId)}</div>`;
        const cardHtml = `<div draggable="true" data-task="${t.name}" title="${frappe.utils.escape_html(tip)}" class="us-task-card us-stream-${t.work_stream || 'Build'} ${t.is_overdue ? 'us-task-overdue' : ''} ${/AWAITING RETURN/i.test(t.subject||"") ? "us-task-awaiting" : ""} ${/^\[TENTATIVE/i.test(t.subject||"") ? "us-task-tentative" : ""} ${t.status === 'Completed' ? 'us-task-completed' : ''}" style="${state.horizon <= 2 ? `grid-column:${cStart + 1}/span ${cSpan};grid-row:1;margin:3px 2px;z-index:2;` : ''}${isNarrow2D ? 'padding:4px 2px;display:flex;align-items:center;justify-content:center;' : ''}">${bodyHtml}</div>`;
        if (state.horizon > 2) { (dayStacks[cStart] = dayStacks[cStart] || $(`<div class="us-day-stack" style="grid-column:${cStart + 1};grid-row:1;"></div>`).appendTo($track)).append(cardHtml); }
        else {
          const cp = 100 / cols.length, dayFirstCol = cols.findIndex(c => c.date === effDate);
          let anchorHr = sh + (parseInt(sDt.slice(14, 16) || '0', 10) / 60);
          if (state.showWindowPins && t.arrival_start_dt && t.arrival_start_dt.slice(0, 10) === effDate && t.arrival_start_dt < sDt) {
            const aHr = parseInt(t.arrival_start_dt.slice(11, 13), 10) + (parseInt(t.arrival_start_dt.slice(14, 16) || '0', 10) / 60);
            if (dayFirstCol >= 0 && anchorHr > aHr) {
              const effA = Math.max(6, aHr), wp = (anchorHr - effA) * cp, lp = (dayFirstCol + (effA - 6)) * cp;
              const lbl = `from ${t.arrival_start_dt.slice(11,16).replace(/^0/, '')}`;
              $track.append(`<div class="us-soft-start" title="Soft Start: ${lbl} (Hard start ${sDt.slice(11,16)})" style="left:${lp.toFixed(2)}%;width:${wp.toFixed(2)}%;">${state.horizon === 1 ? lbl : ''}</div>`);
              anchorHr = effA;
            }
          }
          const prevT = tIdx > 0 ? sortedEmp[tIdx - 1] : null, nextT = tIdx + 1 < sortedEmp.length ? sortedEmp[tIdx + 1] : null;
          const prevDate = prevT ? (prevT.is_overdue ? today : (prevT.scheduled_start_dt || '').slice(0, 10)) : '';
          const nextDate = nextT ? (nextT.is_overdue ? today : (nextT.scheduled_start_dt || '').slice(0, 10)) : '';
          const isRent = (t.work_stream || '') === 'Rent' && !/AWAITING RETURN/i.test(t.subject || '');
          const rtLeg = isRent ? Math.round((parseInt(t.round_trip_mins || 60, 10)) / 2) : 0;
          const inTrv = isRent ? rtLeg : (prevDate === effDate ? parseInt(t.est_travel_mins || 0, 10) : 0);
          if (inTrv > 0 && dayFirstCol >= 0 && anchorHr > 6) {
            const trvHrs = inTrv / 60, stH = Math.max(6, anchorHr - trvHrs), wp = (anchorHr - stH) * cp, lp = (dayFirstCol + (stH - 6)) * cp;
            if (wp > 0.2) $track.append(`<div class="us-travel-spacer" title="${isRent ? 'Depot Outbound' : 'Site Travel'}: ${inTrv}m travel" style="left:${lp.toFixed(2)}%;width:${wp.toFixed(2)}%;"><span class="us-travel-lbl">${state.horizon === 1 ? inTrv + 'm travel' : inTrv + 'm'}</span></div>`);
          }
          const softSpan = (t.arrival_start_dt && t.arrival_start_dt.slice(0, 10) === effDate && t.arrival_start_dt < sDt) ? ((sh + parseInt(sDt.slice(14, 16) || '0', 10) / 60) - (parseInt(t.arrival_start_dt.slice(11, 13), 10) + parseInt(t.arrival_start_dt.slice(14, 16) || '0', 10) / 60)) : 0;
          if (state.showWindowPins && isRent && softSpan > 0 && dayFirstCol >= 0) {
            const eHr = eh + (parseInt(eDt.slice(14, 16) || '0', 10) / 60), enH = Math.min(18, eHr + softSpan), wp = (enH - eHr) * cp, lp = (dayFirstCol + (eHr - 6)) * cp;
            const endTot = Math.round(enH * 60), fLbl = `to ${Math.floor(endTot / 60)}:${String(endTot % 60).padStart(2, '0')}`;
            if (wp > 0.2) $track.append(`<div class="us-soft-finish" title="Soft Finish Window: ${fLbl}" style="left:${lp.toFixed(2)}%;width:${wp.toFixed(2)}%;">${state.horizon === 1 ? fLbl : ''}</div>`);
          }
          const pins = windowPinHtml(t, effDate, dayFirstCol, cp);
          if (pins) $track.append(pins);
          $track.append(cardHtml);
        }
      });
      if (state.horizon > 7) {
        const dc = { Rent: '#0D9488', Install: '#16A34A', Build: '#D97706', Maintain: '#DB2777' };
        Object.entries(dayTasks30).forEach(([cIdx, items]) => {
          const dots = items.slice(0, 3).map(x => `<span class="us-30d-dot" style="background:${x.t.is_overdue ? '#DC2626' : (dc[x.t.work_stream] || '#2563EB')};"></span>`).join('');
          const cnt = items.length > 1 ? `<span style="font-size:10px;font-weight:700;color:#334155;">${items.length}</span>` : '';
          $(`<div class="us-30d-cell" title="${frappe.utils.escape_html(items.map(x => x.tip).join('\n'))}" style="grid-column:${+cIdx + 1};grid-row:1;">${dots}${cnt}</div>`)
            .on('click', (e) => { e.stopPropagation(); state.startDate = items[0].dt; state.horizon = 1; $root.find('.us-hz-btn').removeClass('btn-primary').addClass('btn-default'); $root.find('.us-hz-btn[data-hz="1"]').removeClass('btn-default').addClass('btn-primary'); loadData(); }).appendTo($track);
        });
      }
      $body.append($row);
    });
    const unass = filterTasks(state.data.unassigned);
    $root.find('.us-unass-cnt').text(unass.length);
    $root.find('.us-unassigned-tray').toggle(state.showTray && unass.length > 0);
    const $tray = $root.find('.us-tray-cards').empty();
    unass.forEach(t => {
      const meta = formatCardMeta(t), bdg = meta.actCode ? `<span class="us-act-pill">${frappe.utils.escape_html(meta.actCode)}</span> ` : '', chk = state.selectedIds.has(t.name) ? 'checked' : '';
      $tray.append(`<div draggable="true" data-task="${t.name}" class="us-unass-card"><div style="display:flex;align-items:center;gap:6px;"><input type="checkbox" class="us-tchk" data-task="${t.name}" ${chk}/><strong>${bdg}${frappe.utils.escape_html(meta.title)}</strong></div><div style="font-size:11px;color:#64748B;margin-top:3px;">${frappe.utils.escape_html(meta.subId)} &middot; ${(t.scheduled_start_dt || '').slice(0, 16)}</div></div>`);
    });
    renderInspector();
  }
  function renderInspector() {
    const $ins = $root.find('.us-inspector'), t = state.selectedTask;
    if (!t || state.tvMode) { $ins.hide(); return; }
    const meta = formatCardMeta(t), tm = t.scheduled_start_dt ? `${t.scheduled_start_dt.slice(0, 16)} to ${(t.scheduled_end_dt || '').slice(11, 16)}` : 'Unscheduled';
    $ins.show().html(`<div class="us-insp-top"><div><strong>${meta.actCode ? '[' + meta.actCode + '] ' : ''}${frappe.utils.escape_html(meta.title)}</strong> <span class="us-insp-sub">${frappe.utils.escape_html(meta.subId)} &middot; ${tm}</span></div><div style="display:flex;gap:6px;"><a class="btn btn-xs btn-default" href="/app/task/${t.name}">Open Task</a><button class="btn btn-xs btn-default us-insp-close">Close</button></div></div>`);
  }
  function load() {
    frappe.call({ method: 'unified_scheduler.api.get_dispatch_board_data', args: { start_date: state.startDate, end_date: frappe.datetime.add_days(state.startDate, state.horizon - 1), tv_mode: state.tvMode }, callback(r) { if (r.message) { state.data = r.message; render(); } } });
  }
  $root.on('click', '.us-nav-prev', () => { state.startDate = frappe.datetime.add_days(state.startDate, -state.horizon); load(); });
  $root.on('click', '.us-nav-next', () => { state.startDate = frappe.datetime.add_days(state.startDate, state.horizon); load(); });
  $root.on('click', '.us-nav-today', () => { state.startDate = frappe.datetime.get_today(); load(); });
  $root.on('click', '.us-hz-grp button', function() { state.horizon = parseInt($(this).data('hz'), 10); $root.find('.us-hz-grp button').removeClass('btn-primary').addClass('btn-default'); $(this).removeClass('btn-default').addClass('btn-primary'); load(); });
  $root.on('click', '.us-pg-first', () => { state.pageIdx = 0; render(); });
  $root.on('click', '.us-pg-prev', () => { $root.find('.us-timeline-scroll').animate({scrollTop: 0}, 180); });
  $root.on('click', '.us-pg-next', () => { $root.find('.us-timeline-scroll').animate({scrollTop: 12 * 52}, 180); });
  $root.on('click', '.us-pg-last', () => { state.pageIdx = Math.max(0, Math.ceil((state.data.resources || []).length / state.pageSize) - 1); render(); });
  $root.on('click', '.us-refresh', load);
  $root.on('click', '.us-chip-unass', () => { state.showTray = !state.showTray; render(); });
  $root.on('click', '.us-insp-close', () => { state.selectedTask = null; renderInspector(); });
  $root.on('click', '.us-window-pin-toggle', () => {
    state.showWindowPins = !state.showWindowPins;
    if (!state.tvMode) localStorage.setItem('us_show_window_pins', state.showWindowPins ? '1' : '0');
    syncWindowPinButton();
    render();
  });
  $root.on('click', '[data-task]', function(e) { if ($(e.target).is('input')) return; frappe.set_route('Form', 'Task', $(this).data('task')); });
  $root.on('change', '.us-tchk', function() { const id = $(this).data('task'); if (this.checked) state.selectedIds.add(id); else state.selectedIds.delete(id); });
  $root.on('click', '.us-sel-all', () => { const u = filterTasks(state.data.unassigned); if (state.selectedIds.size === u.length) state.selectedIds.clear(); else u.forEach(t => state.selectedIds.add(t.name)); render(); });
  $root.on('click', '.us-tv-toggle', () => {
    state.tvMode = state.tvMode ? 0 : 1;
    state.showWindowPins = state.tvMode ? false : localStorage.getItem('us_show_window_pins') !== '0';
    syncTvModeUI();
    syncWindowPinButton();
    if (state.tvMode) {
      if (!document.fullscreenElement && document.documentElement.requestFullscreen) {
        document.documentElement.requestFullscreen().catch(() => {});
      }
    } else if (document.fullscreenElement && document.exitFullscreen) {
      document.exitFullscreen().catch(() => {});
    }
    load();
  });
  document.addEventListener('fullscreenchange', () => {
    if (!document.fullscreenElement && state.tvMode) {
      state.tvMode = 0;
      state.showWindowPins = localStorage.getItem('us_show_window_pins') !== '0';
      syncTvModeUI();
      syncWindowPinButton();
      load();
    }
  });
  $root.on('click', '.us-auto-sched', () => { const ids = [...state.selectedIds]; if (!ids.length) return; frappe.call({ method: 'unified_scheduler.api.auto_schedule_tomorrow_plus', args: { task_names: JSON.stringify(ids) }, callback() { state.selectedIds.clear(); load(); } }); });
  $root.on('dragstart', '[draggable="true"]', function(e) { e.originalEvent.dataTransfer.setData('text/plain', $(this).data('task')); });
  $root.on('dragover', '.us-bg-slot', e => e.preventDefault());
  $root.on('drop', '.us-bg-slot', function(e) {
    e.preventDefault();
    const taskName = e.originalEvent.dataTransfer.getData('text/plain'), emp = $(this).closest('.us-grid-row').data('emp'), dt = $(this).data('date'), hr = String($(this).data('hour')).padStart(2, '0');
    const tObj = [...(state.data.tasks || []), ...(state.data.unassigned || [])].find(x => x.name === taskName), dur = Math.max(1, Math.ceil(parseFloat((tObj && tObj.budgeted_hours) || 2))), endHr = String(Math.min(23, parseInt(hr, 10) + dur)).padStart(2, '0');
    frappe.call({ method: 'unified_scheduler.api.apply_schedule_mutation', args: { task_name: taskName, updates_dict: JSON.stringify({ assigned_employee: emp, scheduled_start_dt: `${dt} ${hr}:00:00`, scheduled_end_dt: `${dt} ${endHr}:00:00` }) }, callback: load });
  });
  load();
};