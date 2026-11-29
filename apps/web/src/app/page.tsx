export default function Home() {
  return (
    <main className="shell">
      <header className="topbar">
        <p className="brand">OmniTriage AI</p>
        <span className="environment">Prototype</span>
      </header>
      <section className="intro">
        <p className="eyebrow">Clinician decision support</p>
        <h1>Triage workspace</h1>
        <p className="muted">
          The queue and patient workflows are not connected yet. This starter page is a
          scaffold for the clinician-facing application.
        </p>
      </section>
      <section className="empty-state" aria-labelledby="queue-title">
        <h2 id="queue-title">Priority queue</h2>
        <p>No patient data is loaded in this scaffold.</p>
      </section>
      <aside className="disclaimer">
        AI suggestion. Not a diagnosis. No clinical decisions should be made using this prototype.
      </aside>
    </main>
  );
}
