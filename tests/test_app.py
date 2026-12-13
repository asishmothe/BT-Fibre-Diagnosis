from app import app


# Test whether the homepage loads
def test_homepage():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"OTDR Fault Analysis" in response.data


# Test fibre break prediction
def test_fibre_break():
    client = app.test_client()

    response = client.post("/", data={
        "distance": "2.5",
        "loss": "25",
        "reflectance": "-30",
        "power": "-38",
        "status": "0"
    })

    assert response.status_code == 200
    assert b"Fibre Break" in response.data


# Test invalid input
def test_invalid_input():
    client = app.test_client()

    response = client.post("/", data={
        "distance": "-5",
        "loss": "25",
        "reflectance": "-30",
        "power": "-38",
        "status": "0"
    })

    assert b"Please enter valid measurement values" in response.data