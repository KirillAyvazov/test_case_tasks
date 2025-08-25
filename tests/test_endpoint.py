import pytest


def test_create_task(test_app):
    data = {"title": "test_task", "description": "test_description", "status": "created"}
    result = test_app.post("/task", json=data)
    assert result.status_code == 201

    task_id = result.json().get("task_id")
    result = test_app.delete(f"/task/{task_id}")
    assert result.status_code == 200


def test_create_task_no_title(test_app):
    data = {"description": "test_description", "status": "created"}
    result = test_app.post("/task", json=data)
    assert result.status_code == 422


def test_create_task_no_description(test_app):
    data = {"title": "test_task", "status": "created"}
    result = test_app.post("/task", json=data)
    assert result.status_code == 422


def test_create_no_status(test_app):
    data = {"title": "test_task", "description": "test_description"}
    result = test_app.post("/task", json=data)
    assert result.status_code == 422


def test_get_task_by_id(test_app):
    data = {"title": "test_task", "description": "test_description", "status": "created"}
    result = test_app.post("/task", json=data)
    assert result.status_code == 201

    task_id = result.json().get("task_id")

    result = test_app.get(f"/task/{task_id}")
    assert result.status_code == 200
    for i_field in ["title", "description", "status"]:
        assert i_field in result.json().keys()

    result = test_app.delete(f"/task/{task_id}")
    assert result.status_code == 200


def test_get_task_by_id_not_found(test_app):
    result = test_app.get(f"/task/21879c91-1499-481b-b84b-8dd082a1cc21")
    assert result.status_code == 404


def test_update_task(test_app):
    data = {"title": "test_task", "description": "test_description", "status": "created"}
    result = test_app.post("/task", json=data)
    assert result.status_code == 201

    task_id = result.json().get("task_id")

    result = test_app.get(f"/task/{task_id}")
    assert result.status_code == 200
    for i_field in ["title", "description", "status"]:
        assert i_field in result.json().keys()

    update_data = {"title": "update_test_task", "description": "update_test_description", "status": "created"}
    result = test_app.patch(f"/task/{task_id}", json=update_data)
    assert result.status_code == 200
    for i_key, i_val in update_data.items():
        assert i_val == result.json().get(i_key)

    result = test_app.delete(f"/task/{task_id}")
    assert result.status_code == 200


def test_update_task_not_found(test_app):
    update_data = {"title": "update_test_task", "description": "update_test_description", "status": "created"}
    result = test_app.patch(f"/task/21879c91-1499-481b-b84b-8dd082a1cc21", json=update_data)
    assert result.status_code == 404


def test_get_task_list(test_app):
    result = test_app.get(f"/task")
    assert result.status_code == 200
    for i_field in ["items", "total", "total", "size", "pages"]:
        assert i_field in result.json().keys()
