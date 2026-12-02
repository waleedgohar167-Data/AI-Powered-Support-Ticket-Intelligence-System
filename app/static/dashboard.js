(() => {
  "use strict";

  const state = {
    tickets: [],
    total: 0,
    selectedId: null,
    health: "unknown",
    loading: false,
    lastUpdated: null,
  };

  const CATEGORY_ORDER = ["Billing", "Technical Support", "Account", "General Inquiry", "Other"];
  const PRIORITY_ORDER = ["Critical", "High", "Medium", "Low"];
  const PRIORITY_COLORS = {
    Critical: "#df6f82",
    High: "#e7a340",
    Medium: "#8b7be1",
    Low: "#53b5a0",
  };
  const CATEGORY_ICONS = {
    Billing: "$",
    "Technical Support": "⌘",
    Account: "◉",
    "General Inquiry": "i",
    Other: "…",
  };
  const $ = (id) => document.getElementById(id);

  function escapeText(value) {
    return String(value ?? "");
  }

  function makeElement(tag, className, text) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== undefined) element.textContent = escapeText(text);
    return element;
  }

  function showToast(message) {
    const toast = $("toast");
    toast.textContent = message;
    toast.classList.add("visible");
    window.clearTimeout(showToast.timer);
    showToast.timer = window.setTimeout(() => toast.classList.remove("visible"), 2800);
  }

  function showError(message) {
    $("errorMessage").textContent = message;
    $("errorBanner").classList.remove("hidden");
  }

  function hideError() {
    $("errorBanner").classList.add("hidden");
  }

  function dateLabel(value, includeTime = false) {
    if (!value) return "—";
    const date = new Date(value);
    if (Number.isNaN(date.getTime())) return "—";
    const options = includeTime
      ? { month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }
      : { month: "short", day: "numeric" };
    return new Intl.DateTimeFormat(undefined, options).format(date);
  }

  function percent(count, total) {
    return total > 0 ? Math.round((count / total) * 100) : 0;
  }

  async function fetchJson(url, options = {}) {
    const response = await fetch(url, {
      ...options,
      headers: { Accept: "application/json", ...(options.headers || {}) },
    });
    const contentType = response.headers.get("content-type") || "";
    const data = contentType.includes("application/json") ? await response.json() : null;
    if (!response.ok) {
      const detail = data?.detail;
      throw new Error(typeof detail === "string" ? detail : `Request failed (${response.status}).`);
    }
    return data;
  }

  async function loadDashboard({ quiet = false } = {}) {
    if (state.loading) return;
    state.loading = true;
    $("refreshButton").disabled = true;
    if (!quiet) hideError();
    try {
      const [healthResult, ticketResult] = await Promise.allSettled([
        fetchJson("/health"),
        fetchJson("/tickets?skip=0&limit=100"),
      ]);

      if (healthResult.status === "fulfilled") {
        state.health = healthResult.value?.status === "ok" && healthResult.value?.database === "ok" ? "online" : "offline";
      } else {
        state.health = "offline";
      }
      renderHealth();

      if (ticketResult.status === "rejected") throw ticketResult.reason;
      state.tickets = Array.isArray(ticketResult.value?.items) ? ticketResult.value.items : [];
      state.total = Number(ticketResult.value?.total ?? state.tickets.length);
      state.lastUpdated = new Date();
      if (!state.tickets.some((ticket) => ticket.id === state.selectedId)) {
        state.selectedId = state.tickets[0]?.id ?? null;
      }
      renderAll();
      if (state.health === "offline") {
        showError("Ticket data loaded, but the health endpoint is unavailable. Check the API and database status.");
      }
    } catch (error) {
      showError(`Could not load live ticket data: ${error.message}`);
      $("ticketTableBody").replaceChildren(makeElement("tr", "", ""));
      const row = $("ticketTableBody").firstElementChild;
      const cell = makeElement("td", "table-message", "The dashboard could not retrieve tickets. Check that the FastAPI server is running, then refresh.");
      cell.colSpan = 5;
      row.appendChild(cell);
      renderHealth();
    } finally {
      state.loading = false;
      $("refreshButton").disabled = false;
    }
  }

  function renderHealth() {
    const dot = $("sidebarSystemDot");
    const label = $("sidebarSystemText");
    const online = state.health === "online";
    dot.className = `system-dot ${online ? "online" : "offline"}`;
    label.textContent = online ? "All services online" : "Service unavailable";
  }

  function renderMetrics() {
    const completed = state.tickets.filter((ticket) => ticket.analysis_status === "completed").length;
    const urgent = state.tickets.filter((ticket) => ["High", "Critical"].includes(ticket.priority)).length;
    const review = state.tickets.filter((ticket) => ticket.needs_human_review === true).length;
    $("totalTickets").textContent = state.total.toLocaleString();
    $("analyzedTickets").textContent = completed.toLocaleString();
    $("highPriorityTickets").textContent = urgent.toLocaleString();
    $("reviewTickets").textContent = review.toLocaleString();
    $("ticketCoverage").textContent = state.total > state.tickets.length
      ? `Showing latest ${state.tickets.length} records`
      : "All stored records loaded";
    $("analysisRate").textContent = `${percent(completed, state.tickets.length)}% COMPLETE`;
    $("navTicketCount").textContent = state.total > 99 ? "99+" : String(state.total);
  }

  function renderCategories() {
    const analyzed = state.tickets.filter((ticket) => ticket.category);
    const counts = CATEGORY_ORDER.map((category) => ({
      category,
      count: analyzed.filter((ticket) => ticket.category === category).length,
    }));
    const maximum = Math.max(1, ...counts.map((item) => item.count));
    const container = $("categoryBreakdown");
    container.replaceChildren();

    for (const item of counts) {
      const row = makeElement("div", "category-row");
      row.appendChild(makeElement("span", "category-name", item.category));
      const track = makeElement("div", "category-track");
      const fill = makeElement("div", "category-fill");
      fill.style.width = `${(item.count / maximum) * 100}%`;
      track.appendChild(fill);
      row.appendChild(track);
      row.appendChild(makeElement("span", "category-value", item.count));
      container.appendChild(row);
    }
    $("categoryCoverage").textContent = `${analyzed.length} categorized tickets in the latest ${state.tickets.length} loaded records`;
  }

  function renderPriorities() {
    const analyzed = state.tickets.filter((ticket) => ticket.priority);
    const counts = PRIORITY_ORDER.map((priority) => ({
      priority,
      count: analyzed.filter((ticket) => ticket.priority === priority).length,
    }));
    const total = analyzed.length;
    $("priorityTotal").textContent = total.toLocaleString();
    const legend = $("priorityLegend");
    const stack = $("priorityStack");
    legend.replaceChildren();
    stack.replaceChildren();

    for (const item of counts) {
      const legendItem = makeElement("div", "legend-item");
      const dot = makeElement("span", "legend-dot");
      dot.style.backgroundColor = PRIORITY_COLORS[item.priority];
      legendItem.append(dot, makeElement("span", "", `${item.priority} · ${item.count}`));
      legend.appendChild(legendItem);

      if (total > 0 && item.count > 0) {
        const segment = makeElement("div", "priority-segment");
        segment.style.width = `${(item.count / total) * 100}%`;
        segment.style.backgroundColor = PRIORITY_COLORS[item.priority];
        segment.title = `${item.priority}: ${item.count}`;
        stack.appendChild(segment);
      }
    }
  }

  function pill(text, className) {
    return makeElement("span", `pill ${className}`, text || "Unclassified");
  }

  function filteredTickets() {
    const search = $("ticketSearch").value.trim().toLowerCase();
    const category = $("categoryFilter").value;
    const priority = $("priorityFilter").value;
    const review = $("reviewFilter").value;
    return state.tickets.filter((ticket) => {
      if (category && ticket.category !== category) return false;
      if (priority && ticket.priority !== priority) return false;
      if (review !== "" && String(ticket.needs_human_review) !== review) return false;
      if (search) {
        const haystack = `${ticket.id} ${ticket.ticket_ref} ${ticket.message} ${ticket.intent || ""}`.toLowerCase();
        if (!haystack.includes(search)) return false;
      }
      return true;
    });
  }

  function renderTickets() {
    const tickets = filteredTickets();
    const body = $("ticketTableBody");
    body.replaceChildren();
    if (!tickets.length) {
      const row = makeElement("tr");
      const cell = makeElement("td", "table-message", state.tickets.length ? "No tickets match these filters." : "No tickets have been submitted yet.");
      cell.colSpan = 5;
      row.appendChild(cell);
      body.appendChild(row);
    } else {
      for (const ticket of tickets) {
        const row = makeElement("tr", `ticket-row ${ticket.id === state.selectedId ? "selected" : ""}`);
        row.tabIndex = 0;
        row.setAttribute("role", "button");
        row.setAttribute("aria-label", `Open ticket ${ticket.id}`);
        row.addEventListener("click", () => selectTicket(ticket.id));
        row.addEventListener("keydown", (event) => {
          if (event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            selectTicket(ticket.id);
          }
        });

        const ticketCell = makeElement("td");
        const primary = makeElement("div", "ticket-primary");
        primary.appendChild(makeElement("span", "ticket-mini-icon", CATEGORY_ICONS[ticket.category] || "▤"));
        const title = makeElement("div", "ticket-title");
        title.appendChild(makeElement("strong", "", ticket.message || "Empty ticket message"));
        title.appendChild(makeElement("small", "", `#${ticket.id} · ${String(ticket.ticket_ref || "").slice(0, 8)}`));
        primary.appendChild(title);
        ticketCell.appendChild(primary);

        const categoryCell = makeElement("td");
        categoryCell.appendChild(pill(ticket.category, "category"));
        const priorityCell = makeElement("td");
        priorityCell.appendChild(pill(ticket.priority, `priority-${String(ticket.priority || "").toLowerCase()}`));
        const reviewCell = makeElement("td");
        reviewCell.appendChild(pill(ticket.needs_human_review === true ? "Needs review" : ticket.needs_human_review === false ? "No review" : "Pending", ticket.needs_human_review === true ? "review-yes" : ticket.needs_human_review === false ? "review-no" : "review-pending"));
        const dateCell = makeElement("td", "", dateLabel(ticket.created_at));
        row.append(ticketCell, categoryCell, priorityCell, reviewCell, dateCell);
        body.appendChild(row);
      }
    }
    $("tableSummary").textContent = `${tickets.length} shown · ${state.tickets.length} loaded · ${state.total} total`;
  }

  function selectTicket(id) {
    state.selectedId = id;
    renderTickets();
    renderDetail();
  }

  function renderDetail() {
    const ticket = state.tickets.find((item) => item.id === state.selectedId);
    const empty = $("ticketDetail");
    const content = $("ticketDetailContent");
    if (!ticket) {
      empty.classList.remove("hidden");
      content.classList.add("hidden");
      return;
    }
    empty.classList.add("hidden");
    content.classList.remove("hidden");
    $("detailTicketId").textContent = `TICKET #${ticket.id} · ${String(ticket.ticket_ref || "").slice(0, 8)}`;
    const status = $("detailStatus");
    status.textContent = ticket.analysis_status || "unknown";
    status.className = `status-pill ${ticket.analysis_status === "failed" ? "status-failed" : ticket.analysis_status === "pending" ? "status-pending" : ""}`;

    const tags = $("detailTags");
    tags.replaceChildren();
    tags.append(pill(ticket.category, "category"), pill(ticket.priority, `priority-${String(ticket.priority || "").toLowerCase()}`));
    if (ticket.sentiment) tags.appendChild(pill(ticket.sentiment, "category"));
    if (ticket.prompt_injection_detected) tags.appendChild(pill("Injection flagged", "review-yes"));
    $("detailMessage").textContent = ticket.message || "No customer message provided.";
    $("detailIntent").textContent = ticket.intent || "Not available";

    const reviewCallout = $("reviewCallout");
    if (ticket.needs_human_review) {
      reviewCallout.classList.remove("hidden");
      $("detailReviewReason").textContent = ticket.review_reason || "A support specialist should review this ticket.";
    } else {
      reviewCallout.classList.add("hidden");
    }
    const draft = ticket.response_draft || "No response draft is available for this ticket.";
    $("detailDraft").textContent = draft;
    $("copyDraftButton").disabled = !ticket.response_draft;
    $("detailProvider").textContent = ticket.ai_provider ? `AI: ${ticket.ai_provider} · ${ticket.ai_model || "model not recorded"}` : "AI provider: not recorded";
    $("detailCreated").textContent = dateLabel(ticket.created_at, true);
  }

  function renderAll() {
    renderMetrics();
    renderCategories();
    renderPriorities();
    renderTickets();
    renderDetail();
    $("lastUpdated").textContent = state.lastUpdated ? `Last synchronized ${state.lastUpdated.toLocaleTimeString([], { hour: "numeric", minute: "2-digit", second: "2-digit" })}` : "Not yet synchronized";
  }

  async function createTicket(event) {
    event.preventDefault();
    const message = $("newTicketMessage").value.trim();
    const button = $("submitTicketButton");
    const error = $("dialogError");
    error.classList.add("hidden");
    if (!message) {
      error.textContent = "Enter a customer message before submitting.";
      error.classList.remove("hidden");
      return;
    }
    button.disabled = true;
    button.textContent = "Analyzing…";
    try {
      const created = await fetchJson("/tickets/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
      });
      $("newTicketDialog").close();
      $("newTicketForm").reset();
      await loadDashboard({ quiet: true });
      if (state.tickets.some((ticket) => ticket.id === created.id)) selectTicket(created.id);
      showToast(`Ticket #${created.id} submitted · ${created.analysis_status}`);
    } catch (requestError) {
      error.textContent = requestError.message;
      error.classList.remove("hidden");
    } finally {
      button.disabled = false;
      button.textContent = "Analyze ticket";
    }
  }

  async function copyDraft() {
    const ticket = state.tickets.find((item) => item.id === state.selectedId);
    if (!ticket?.response_draft) return;
    try {
      await navigator.clipboard.writeText(ticket.response_draft);
      showToast("Response draft copied to clipboard.");
    } catch {
      showToast("Clipboard access is unavailable in this browser.");
    }
  }

  function bindEvents() {
    $("refreshButton").addEventListener("click", () => loadDashboard());
    $("ticketsNavLink").addEventListener("click", () => $("ticketSearch").focus());
    $("dismissError").addEventListener("click", hideError);
    $("ticketSearch").addEventListener("input", renderTickets);
    ["categoryFilter", "priorityFilter", "reviewFilter"].forEach((id) => $(id).addEventListener("change", renderTickets));
    $("clearFiltersButton").addEventListener("click", () => {
      $("ticketSearch").value = "";
      $("categoryFilter").value = "";
      $("priorityFilter").value = "";
      $("reviewFilter").value = "";
      renderTickets();
    });
    $("newTicketButton").addEventListener("click", () => {
      $("dialogError").classList.add("hidden");
      $("newTicketDialog").showModal();
      $("newTicketMessage").focus();
    });
    ["closeDialogButton", "cancelTicketButton"].forEach((id) => $(id).addEventListener("click", () => $("newTicketDialog").close()));
    $("newTicketForm").addEventListener("submit", createTicket);
    $("copyDraftButton").addEventListener("click", copyDraft);
  }

  function init() {
    $("currentDate").textContent = new Intl.DateTimeFormat(undefined, { weekday: "short", month: "short", day: "numeric" }).format(new Date());
    bindEvents();
    loadDashboard();
  }

  document.addEventListener("DOMContentLoaded", init, { once: true });
})();
