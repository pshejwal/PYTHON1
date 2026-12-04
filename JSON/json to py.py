import json
json_var="""
{
    "country":{
        "name":"INDIA",
        "languages_spoken":[
            {
                "names":["Hindi","English","Bengali","Telugu"]
            }
        ]
    }
}
"""
var=json.loads(json_var)
print(var)