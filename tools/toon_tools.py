from toon import encode, decode

data =  {
    "id": "INC930001",
    "created_at": "2025-09-01T08:30:00",
    "short_description": "High latency observed in API responses",
    "description": "High latency observed in API responses",
    "service": "cache-cluster",
    "impact": 3,
    "state": "closed"
  }

if __name__=="__main__":
    toon_str = encode(data)
    print(toon_str)
    parsed = decode(toon_str)
    print(parsed)

