import { useEffect, useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [bugs, setBugs] = useState([]);
  const [dashboard, setDashboard] = useState(null);

  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [steps, setSteps] = useState("");
  const [expected, setExpected] = useState("");
  const [actual, setActual] = useState("");
  const [severity, setSeverity] = useState("Medium");
  const [assignedTo, setAssignedTo] = useState("");

  const [search, setSearch] = useState("");
  const [statusFilter, setStatusFilter] = useState("All");
  const [severityFilter, setSeverityFilter] = useState("All");

  useEffect(() => {
    loadData();
  }, []);

  async function loadData() {
    const bugsResponse = await fetch(`${API_URL}/bugs`);
    const bugsData = await bugsResponse.json();

    const dashboardResponse = await fetch(`${API_URL}/dashboard`);
    const dashboardData = await dashboardResponse.json();

    setBugs(bugsData);
    setDashboard(dashboardData);
  }

  async function createBug(event) {
    event.preventDefault();

    if (!title.trim() || !description.trim()) {
      alert("Please enter a bug title and description.");
      return;
    }

    await fetch(`${API_URL}/bugs`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        title,
        description,
        steps_to_reproduce: steps,
        expected_result: expected,
        actual_result: actual,
        severity,
        status: "Open",
        assigned_to: assignedTo || null,
      }),
    });

    setTitle("");
    setDescription("");
    setSteps("");
    setExpected("");
    setActual("");
    setSeverity("Medium");
    setAssignedTo("");

    loadData();
  }

  async function updateStatus(id, status) {
    await fetch(`${API_URL}/bugs/${id}`, {
      method: "PATCH",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ status }),
    });

    loadData();
  }

  async function deleteBug(id) {
    await fetch(`${API_URL}/bugs/${id}`, {
      method: "DELETE",
    });

    loadData();
  }

  const filteredBugs = bugs.filter((bug) => {
    const matchesSearch =
      bug.title.toLowerCase().includes(search.toLowerCase()) ||
      bug.description.toLowerCase().includes(search.toLowerCase());

    const matchesStatus =
      statusFilter === "All" || bug.status === statusFilter;

    const matchesSeverity =
      severityFilter === "All" || bug.severity === severityFilter;

    return matchesSearch && matchesStatus && matchesSeverity;
  });

  return (
    <main className="page">
      <header className="header">
        <p className="eyebrow">QA / SDET Portfolio Project</p>
        <h1>BugTrack Lite</h1>
        <p>
          A full-stack defect tracking system for documenting bugs, severity,
          reproduction steps, expected results, actual results, and QA status
          workflows.
        </p>
      </header>

      <section className="dashboard-grid">
        <DashboardCard label="Total Bugs" value={dashboard?.total || 0} />
        <DashboardCard label="Open" value={dashboard?.open || 0} />
        <DashboardCard label="In Progress" value={dashboard?.in_progress || 0} />
        <DashboardCard label="Resolved" value={dashboard?.resolved || 0} />
        <DashboardCard label="Critical" value={dashboard?.critical || 0} />
      </section>

      <section className="layout">
        <form className="form-card" onSubmit={createBug}>
          <h2>Create Bug Report</h2>

          <Input
            label="Bug Title"
            value={title}
            setValue={setTitle}
            placeholder="Login button does not respond"
          />

          <Textarea
            label="Description"
            value={description}
            setValue={setDescription}
            placeholder="Describe the issue clearly."
          />

          <Textarea
            label="Steps to Reproduce"
            value={steps}
            setValue={setSteps}
            placeholder={"1. Open the app\n2. Click Login\n3. Observe the error"}
          />

          <Textarea
            label="Expected Result"
            value={expected}
            setValue={setExpected}
            placeholder="User should be logged in successfully."
          />

          <Textarea
            label="Actual Result"
            value={actual}
            setValue={setActual}
            placeholder="Button does not respond after being clicked."
          />

          <label>
            Severity
            <select
              value={severity}
              onChange={(event) => setSeverity(event.target.value)}
            >
              <option>Low</option>
              <option>Medium</option>
              <option>High</option>
              <option>Critical</option>
            </select>
          </label>

          <Input
            label="Assigned To"
            value={assignedTo}
            setValue={setAssignedTo}
            placeholder="QA Tester / Developer"
          />

          <button className="primary-button" type="submit">
            Add Bug
          </button>
        </form>

        <section className="bugs-section">
          <div className="filters">
            <input
              value={search}
              onChange={(event) => setSearch(event.target.value)}
              placeholder="Search bugs..."
            />

            <select
              value={statusFilter}
              onChange={(event) => setStatusFilter(event.target.value)}
            >
              <option>All</option>
              <option>Open</option>
              <option>In Progress</option>
              <option>Resolved</option>
              <option>Closed</option>
            </select>

            <select
              value={severityFilter}
              onChange={(event) => setSeverityFilter(event.target.value)}
            >
              <option>All</option>
              <option>Low</option>
              <option>Medium</option>
              <option>High</option>
              <option>Critical</option>
            </select>
          </div>

          <div className="bug-list">
            {filteredBugs.length === 0 ? (
              <div className="empty-card">No bugs found yet.</div>
            ) : (
              filteredBugs.map((bug) => (
                <BugCard
                  key={bug.id}
                  bug={bug}
                  updateStatus={updateStatus}
                  deleteBug={deleteBug}
                />
              ))
            )}
          </div>
        </section>
      </section>
    </main>
  );
}

function DashboardCard({ label, value }) {
  return (
    <div className="dashboard-card">
      <p>{label}</p>
      <strong>{value}</strong>
    </div>
  );
}

function BugCard({ bug, updateStatus, deleteBug }) {
  return (
    <article className="bug-card">
      <div className="bug-card-header">
        <div>
          <h3>{bug.title}</h3>
          <p>Assigned to: {bug.assigned_to || "Unassigned"}</p>
        </div>

        <div className="badges">
          <span>{bug.severity}</span>
          <span>{bug.status}</span>
        </div>
      </div>

      <p className="description">{bug.description}</p>

      <div className="info-grid">
        <InfoBox title="Steps" content={bug.steps_to_reproduce} />
        <InfoBox title="Expected" content={bug.expected_result} />
        <InfoBox title="Actual" content={bug.actual_result} />
      </div>

      <div className="bug-actions">
        <select
          value={bug.status}
          onChange={(event) => updateStatus(bug.id, event.target.value)}
        >
          <option>Open</option>
          <option>In Progress</option>
          <option>Resolved</option>
          <option>Closed</option>
        </select>

        <button onClick={() => deleteBug(bug.id)}>Delete</button>
      </div>
    </article>
  );
}

function InfoBox({ title, content }) {
  return (
    <div className="info-box">
      <strong>{title}</strong>
      <p>{content || "Not provided"}</p>
    </div>
  );
}

function Input({ label, value, setValue, placeholder }) {
  return (
    <label>
      {label}
      <input
        value={value}
        onChange={(event) => setValue(event.target.value)}
        placeholder={placeholder}
      />
    </label>
  );
}

function Textarea({ label, value, setValue, placeholder }) {
  return (
    <label>
      {label}
      <textarea
        value={value}
        onChange={(event) => setValue(event.target.value)}
        placeholder={placeholder}
        rows="3"
      />
    </label>
  );
}

export default App;