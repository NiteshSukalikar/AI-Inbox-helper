import json

from models.schemas import CandidateReply

schema = CandidateReply.model_json_schema()

print(json.dumps(schema, indent=4))