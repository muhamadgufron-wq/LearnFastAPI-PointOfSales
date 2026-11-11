def test_get_category_resources(client, owner_headers):
    # Buat kategori baru terlebih dahulu
    cat_payload = {"name": "Minuman Segar", "description": "Minuman aneka rasa"}
    res_create = client.post("/category/", headers=owner_headers, json=cat_payload)
    assert res_create.status_code == 201
    created_id = res_create.json()["id"]

    # Ambil resource
    response = client.get("/category/resource", headers=owner_headers)
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert any(item["id"] == created_id and item["label"] == "Minuman Segar" for item in data["data"])
