from flask_brevets import app
import json

def test_submit(client):
    print("Running Submit Test with valid data...")
    data = {
    'km': ['0', '50'],
    'open': ['2025-11-14T08:00', '2025-11-14T09:30'],
    'close': ['2025-11-14T09:00', '2025-11-14T11:00']
    }

    response = client.post('/submit', data=data)
    print("Status Code:", response.status_code)
    print("Response:", response.data.decode())
    assert response.status_code == 200, "Submit valid data should succeed"


def test_display(client):
    print("Running Display Test...")
    response = client.get("/display")
    print("Status Code:", response.status_code)
    assert response.status_code == 200
    
    html = response.data.decode()
    # Check if km values from your test_submit are present in the page HTML
    assert "0" in html, "Expected km=0 in display page"
    assert "50" in html, "Expected km=50 in display page"
    print("Display Test passed!")


def run_tests():
    with app.test_client() as client:
        test_submit(client)
        test_display(client)
    print("All tests passed!")

if __name__ == "__main__":
    run_tests()