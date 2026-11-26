def test_health_repond_ok(client):
    reponse = client.get("/health")

    assert reponse.status_code == 200
    assert reponse.json() == {"status": "ok"}


def test_zone_valide_renvoie_un_numero_de_zone(client):
    reponse = client.post("/zone", json={"x": 295000, "y": 5040000})

    assert reponse.status_code == 200
    assert reponse.json()["zone"] in range(3)  # le modèle de test a 3 zones


def test_zone_refuse_les_coordonnees_hors_montreal(client):
    reponse = client.post("/zone", json={"x": 650000, "y": 5410000})  # Paris

    assert reponse.status_code == 422


def test_zone_refuse_une_position_incomplete(client):
    reponse = client.post("/zone", json={"x": 295000})

    assert reponse.status_code == 422


def test_deux_positions_eloignees_tombent_dans_des_zones_differentes(client):
    """Attrape l'oubli de la conversion mètres -> km.

    Sans le / 1000, toutes les positions tombent dans la même zone.
    """
    ouest = client.post("/zone", json={"x": 280000, "y": 5036000}).json()["zone"]
    centre = client.post("/zone", json={"x": 299000, "y": 5042000}).json()["zone"]

    assert ouest != centre
