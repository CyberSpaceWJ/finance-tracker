import { useState, useEffect } from "react";
import { getTransactions } from "./services/transactionServices";
import TransactionForm from "./components/transactionForm";

import {
  LayoutDashboard,
  ArrowLeftRight,
  Wallet,
  ChartNoAxesCombined,
  Settings,
  Bell,
  Search,
  Plus,
  ArrowUpRight,
  ArrowDownRight
} from "lucide-react";

import "./App.css";

function App() {
  const [transactions, setTransactions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [showForm, setShowForm] = useState(false);

  const loadTransactions = async () => {
    try {
      setLoading(true);
      setError("");

      const data = await getTransactions();
      setTransactions(data);
    } catch (err) {
      console.error("Failed to fetch transactions:", err);
      setError("Unable to load transactions.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadTransactions();
  }, []);

  const totalIncome = transactions
  .filter((t) => t.transaction_type === "income")
  .reduce((sum, t) => sum + Number(t.amount), 0);

  const totalExpenses = transactions
    .filter((t) => t.transaction_type === "expense")
    .reduce((sum, t) => sum + Number(t.amount), 0);

  const totalBalance = totalIncome - totalExpenses;

  const formatCurrency = (amount) =>
    new Intl.NumberFormat("en-SG", {
      style: "currency",
      currency: "SGD",
    }).format(amount);

  return (
    <div className="app-container">

      {/* Sidebar */}
      <aside className="sidebar">
        <h2 className="logo">FinTrack<span>.</span></h2>

        <p className="menu-label">MENU</p>

        <nav>
          <a className="nav-item active">
            <LayoutDashboard size={19} />
            Dashboard
          </a>

          <a className="nav-item">
            <ArrowLeftRight size={19} />
            Transactions
          </a>

          <a className="nav-item">
            <Wallet size={19} />
            My Wallet
          </a>

          <a className="nav-item">
            <ChartNoAxesCombined size={19} />
            Analytics
          </a>
        </nav>

        <div className="sidebar-bottom">
          <a className="nav-item">
            <Settings size={19} />
            Settings
          </a>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">

        <header className="topbar">
          <div>
            <h1>Dashboard</h1>
            <p>Welcome back! Here's your financial overview.</p>
          </div>

          <div className="topbar-actions">
            <button className="icon-button">
              <Search size={19} />
            </button>

            <button className="icon-button">
              <Bell size={19} />
            </button>

            <div className="avatar">WJ</div>
          </div>
        </header>

        {/* Summary Cards */}
        <section className="summary-grid">

          <div className="summary-card balance-card">
            <p>Total Balance</p>
            <h2>{formatCurrency(totalBalance)}</h2>
            <span className="positive">
              <ArrowUpRight size={16} />
              12.8% this month
            </span>
          </div>

          <div className="summary-card">
            <p>Total Income</p>
            <h2>{formatCurrency(totalIncome)}</h2>
            <span className="positive">
              <ArrowUpRight size={16} />
              8.2% this month
            </span>
          </div>

          <div className="summary-card">
            <p>Total Expenses</p>
            <h2>{formatCurrency(totalExpenses)}</h2>
            <span className="negative">
              <ArrowDownRight size={16} />
              3.4% this month
            </span>
          </div>
        </section>

        {/* Transactions */}
        <section className="transactions-section">
          <div className="section-header">
            <div>
              <h2>Recent Transactions</h2>
              <p>Your latest financial activity</p>
            </div>

            <button className="add-button" onClick={() => setShowForm(true)}>
              <Plus size={17} />
              Add Transaction
            </button>
          </div>

          <div className="transaction-table">
            <div className="table-header">
              <span>TRANSACTION</span>
              <span>CATEGORY</span>
              <span>DATE</span>
              <span>AMOUNT</span>
            </div>

            {loading && <p>Loading transactions...</p>}

            {error && <p className="negative">{error}</p>}

            {!loading && !error && transactions.length === 0 && (
              <p>No transactions found.</p>
            )}

            {!loading && !error && transactions.map((transaction) => (
              <div className="transaction-row" key={transaction.id}>
                <span>{transaction.title}</span>
                <span>{transaction.category}</span>
                <span>{transaction.transaction_date}</span>

                <span className={
                  transaction.transaction_type === "income"
                    ? "positive"
                    : "negative"
                }>
                  {transaction.transaction_type === "income" ? "+" : "-"}
                  {formatCurrency(transaction.amount)}
                </span>
              </div>
            ))}
          </div>
        </section>

        {showForm && (<TransactionForm onClose={() => setShowForm(false)} onTransactionCreated={loadTransactions}/>)}
      </main>
    </div>
  );
}

export default App;
