#4. calculator(request) to silmulate server response

def calculator(request):
  match request:
    case [int()|float() as a,"+",int()|float() as b]:
      return{
          "status": 200,
          "rep": a+b
      }
    case [int()|float() as a,"-",int()|float() as b]:
      return{
          "status": 200,
          "rep": a-b
      }
    case [int()|float() as a,"*",int()|float() as b]:
      return{
          "status": 200,
          "rep": a*b
      }
    case [int()|float() as a,"/",int()|float() as b] if b!=0:
      return{
          "status": 200,
          "rep": a/b
      }
    case [int()|float() as a,"/",int()|float() as b]:
      return{
          "status": 400,
          "rep": "Error: Division by zero"
      }
    case _:
      return{
          "status": 400,
          "rep": "Invalid input"
      }

request = ([5, "/", 0])
server_rep = calculator(request)
server_rep