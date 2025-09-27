import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# Datos de prueba
producto_1 = {
    "nombre": "PanFrancés",
    "sku": "PAN-0001",
    "categoria": "Pan",
    "precio_unitario": 1.25,
    "stock": 120
}
producto_2 = {
    "nombre": "Croissant",
    "sku": "PAS-0101",
    "categoria": "Pasteleria",
    "precio_unitario": 2.75,
    "stock": 60
}

def test_crear_producto():
    response = client.post("/apiv1/productos/", json=producto_1)
    assert response.status_code == 201
    data = response.json()
    assert data["sku"] == producto_1["sku"]
    assert data["nombre"] == producto_1["nombre"]

def test_crear_producto_sku_duplicado():
    client.post("/apiv1/productos/", json=producto_2)
    response = client.post("/apiv1/productos/", json=producto_2)
    assert response.status_code == 400
    assert "SKU ya existe" in response.text

def test_listar_productos():
    response = client.get("/apiv1/productos/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_obtener_producto():
    # Crear producto para obtenerlo
    resp = client.post("/apiv1/productos/", json={
        "nombre": "Test",
        "sku": "TEST-001",
        "categoria": "Otros",
        "precio_unitario": 1.0,
        "stock": 10
    })
    producto_id = resp.json()["id"]
    response = client.get(f"/apiv1/productos/{producto_id}")
    assert response.status_code == 200
    assert response.json()["id"] == producto_id

def test_actualizar_producto():
    resp = client.post("/apiv1/productos/", json={
        "nombre": "Actualizar",
        "sku": "ACT-001",
        "categoria": "Pan",
        "precio_unitario": 1.5,
        "stock": 5
    })
    producto_id = resp.json()["id"]
    response = client.put(f"/apiv1/productos/{producto_id}", json={
        "nombre": "Actualizado",
        "categoria": "Pan",
        "precio_unitario": 2.0,
        "stock": 8,
        "disponible": False
    })
    assert response.status_code == 200
    assert response.json()["nombre"] == "Actualizado"

def test_eliminar_producto():
    resp = client.post("/apiv1/productos/", json={
        "nombre": "Eliminar",
        "sku": "ELI-001",
        "categoria": "Otros",
        "precio_unitario": 1.0,
        "stock": 1
    })
    producto_id = resp.json()["id"]
    response = client.delete(f"/apiv1/productos/{producto_id}")
    assert response.status_code == 200 or response.status_code == 204
    # Verificar que ya no existe
    response = client.get(f"/apiv1/productos/{producto_id}")
    assert response.status_code == 404
