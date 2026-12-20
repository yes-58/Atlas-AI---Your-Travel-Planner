from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights

#res = tavily_search("Best 4 Star Hotels in India")
res = search_flights("Flighs from India to Japan")

print(res)
