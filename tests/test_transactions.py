def test_create_transaction(client):
    response = client.post(
        "/transactions/",
        json={
            "title": "Monthly Salary",
            "amount": 4300,
            "transaction_type": "income",
            "category": "Salary",
            "transaction_date": "2026-11-30"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Monthly Salary"
    assert data["amount"] == 4300
    assert data["transaction_type"] == "income"
    assert data["category"] == "Salary"
    assert data["id"] is not None


def test_get_transactions(client):
    client.post(
        "/transactions/",
        json={
            "title": "Lunch",
            "amount": 12.50,
            "transaction_type": "expense",
            "category": "Food",
            "transaction_date": "2026-12-01"
        }
    )

    response = client.get("/transactions/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Lunch"

def test_get_transaction(client):
    create_response = client.post(
            "/transactions/",
            json={
                "title": "Monthly Salary",
                "amount": 4300,
                "transaction_type": "income",
                "category": "Salary",
                "transaction_date": "2026-11-30"
            }
        )

    transaction_id = create_response.json()["id"]

    response = client.get(
        f"/transactions/{transaction_id}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == transaction_id
    assert response.json()["title"] == "Monthly Salary"


def test_invalid_transaction_amount(client):
    response = client.post(
        "/transactions/",
        json={
            "title": "Invalid Expense",
            "amount": -100,
            "transaction_type": "expense",
            "category": "Food",
            "transaction_date": "2026-12-01"
        }
    )

    assert response.status_code == 422

def test_update_transaction(client):
    create_response = client.post(
        "/transactions/",
        json={
            "title": "Lunch",
            "amount": 15,
            "transaction_type": "expense",
            "category": "Food",
            "transaction_date": "2026-12-01"
        }
    )

    transaction_id = create_response.json()["id"]

    response = client.put(
        f"/transactions/{transaction_id}",
        json={
            "title": "Dinner",
            "amount": 25,
            "transaction_type": "expense",
            "category": "Food",
            "transaction_date": "2026-12-01"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Dinner"
    assert response.json()["amount"] == 25


def test_delete_transaction(client):
    create_response = client.post(
        "/transactions/",
        json={
            "title": "Transport",
            "amount": 5,
            "transaction_type": "expense",
            "category": "Transport",
            "transaction_date": "2026-12-01"
        }
    )

    transaction_id = create_response.json()["id"]

    response = client.delete(
        f"/transactions/{transaction_id}"
    )

    assert response.status_code == 200

    get_response = client.get(
        f"/transactions/{transaction_id}"
    )

    assert get_response.status_code == 404

def test_delete_missing_transaction(client):
    response = client.delete(f"/transactions/-1")

    assert response.status_code == 404
    assert response.json()["detail"] == "Transaction not found"


def test_get_missing_transaction(client):
    response = client.get("/transactions/9999")

    assert response.status_code == 404


def test_update_missing_transaction(client):
    response = client.put(
        "/transactions/9999",
        json={
            "title": "Missing transaction",
            "amount": 50,
            "transaction_type": "expense",
            "category": "Other",
            "transaction_date": "2026-12-01"
        }
    )

    assert response.status_code == 404


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to WJ Personal Finance Tracker API",
        "status": "running"
    }


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }