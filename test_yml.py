import yaml

with open("first.yml", "r") as file:
    try:
        data = yaml.safe_load(file)
        print(data)
    except yaml.YAMLError as exc:
        print(exc)