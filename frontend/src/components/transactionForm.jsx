
import { useState } from "react";
import { createTransaction } from "../services/transactionServices";
import { X } from "lucide-react";

function TransactionForm({ onClose, onTransactionCreated }) {
  const [formData, setFormData] = useState({
    title: "",
    amount: "",
    transaction_type: "expense",
    category: "",
    transaction_date: new Date().toISOString().split("T")[0],
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleChange = (event) => {
    const { name, value } = event.target;

    setFormData((previousData) => ({
      ...previousData,
      [name]: value,
    }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();

    setLoading(true);
    setError("");

    try {
      const transactionData = {
        ...formData,
        amount: Number(formData.amount),
      };

      await createTransaction(transactionData);

      await onTransactionCreated();
      onClose();
    } catch (err) {
      console.error("Failed to create transaction:", err);

      setError(
        err.response?.data?.detail ||
        "Unable to create transaction. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="modal-overlay">
      <div className="transaction-modal">

        <div className="modal-header">
          <div>
            <h2>Add Transaction</h2>
            <p>Enter your transaction details below.</p>
          </div>

          <button
            type="button"
            className="icon-button"
            onClick={onClose}
          >
            <X size={19} />
          </button>
        </div>

        <form onSubmit={handleSubmit}>

          <label>Transaction Title</label>
          <input
            type="text"
            name="title"
            placeholder="e.g. Monthly Salary"
            value={formData.title}
            onChange={handleChange}
            required
          />

          <label>Amount (SGD)</label>
          <input
            type="number"
            name="amount"
            placeholder="e.g. 4300"
            value={formData.amount}
            onChange={handleChange}
            min="0.01"
            step="0.01"
            required
          />

          <label>Transaction Type</label>
          <select
            name="transaction_type"
            value={formData.transaction_type}
            onChange={handleChange}
          >
            <option value="expense">Expense</option>
            <option value="income">Income</option>
          </select>

          <label>Category</label>
          <input
            type="text"
            name="category"
            placeholder="e.g. Food, Salary, Transport"
            value={formData.category}
            onChange={handleChange}
            required
          />

          <label>Transaction Date</label>
          <input
            type="date"
            name="transaction_date"
            value={formData.transaction_date}
            onChange={handleChange}
            required
          />

          {error && (
            <p className="form-error">{error}</p>
          )}

          <div className="form-actions">
            <button
              type="button"
              className="cancel-button"
              onClick={onClose}
            >
              Cancel
            </button>

            <button
              type="submit"
              className="add-button"
              disabled={loading}
            >
              {loading ? "Saving..." : "Save Transaction"}
            </button>
          </div>

        </form>
      </div>
    </div>
  );
}

export default TransactionForm;
