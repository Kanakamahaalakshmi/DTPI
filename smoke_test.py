def test_files_present():
    import os
    assert os.path.exists("app.py")
    assert os.path.exists("nutrition.py")
    assert os.path.exists("foods.csv")
    assert os.path.exists("config.yaml")
