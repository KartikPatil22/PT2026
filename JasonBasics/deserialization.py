import json
json_var = """
{
    "Country":{
        "name" : "India",
        "languages_spoken" : [
            {
                "names" : ["Hindi","Marathi","English"]
            }
        ]
    }
} """

var = json.loads(json_var)
print(var)