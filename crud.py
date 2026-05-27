from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Todo API",
    description="A simple Todo management API with CRUD operations",
    version="1.0.0"
)

class Todos(BaseModel):
    id: int
    name: str
    description: str
todos = []

#get all todos
@app.get("/todos", tags=["Todos"], summary="Get all todos", responses={200: {"description": "List of all todos"}})
def get_todos():
    """
    Retrieve all todos from the database.
    
    Returns:
        A dictionary containing the list of todos
    """
    return {"todos": todos}

#create todo
@app.post("/todos", tags=["Todos"], summary="Create a new todo", responses={200: {"description": "Todo created successfully"}})
def create_todo(todo: Todos):
    """
    Create a new todo item.
    
    Args:
        todo: The todo object with id, name, and description
        
    Returns:
        A message confirming the todo was created and the todo object
    """
    todos.append(todo)
    return {"message": "Todo created successfully", "todo": todo}
#update todo
@app.put("/todos/{todo_id}", tags=["Todos"], summary="Update a todo", responses={200: {"description": "Todo updated successfully"}, 404: {"description": "Todo not found"}})
def update_todo(todo_id: int, todo: Todos):
    """
    Update an existing todo item by its ID.
    
    Args:
        todo_id: The ID of the todo to update
        todo: The updated todo object
        
    Returns:
        A message and the updated todo object, or a not found message
    """
    for t in todos:
        if t.id == todo_id:
            t.name = todo.name
            t.description = todo.description
            return {"message": "Todo updated successfully", "todo": t}
    return {"message": "Todo not found"}

# delete todo
@app.delete("/todos/{todo_id}", tags=["Todos"], summary="Delete a todo", responses={200: {"description": "Todo deleted successfully"}})
def delete_todo(todo_id: int):
    """
    Delete a todo item by its ID.
    
    Args:
        todo_id: The ID of the todo to delete
        
    Returns:
        A message confirming the todo was deleted
    """
    global todos
    todos = [todo for todo in todos if todo.id != todo_id]
    return {"message": "Todo deleted successfully"}

# health check api  
@app.get("/health", tags=["System"], summary="Health check", responses={200: {"description": "API is healthy"}})
def health_check():
    """
    Check if the API is running and healthy.
    
    Returns:
        Status indicator
    """
    return {"status": "ok"}

@app.post("/predict", tags=["ML"], summary="Make a prediction", responses={200: {"description": "Prediction result"}})
def predict(data: dict):
    """
    Make a prediction based on input data.
    
    Args:
        data: Input data for prediction
        
    Returns:
        Prediction result
    """
    # Placeholder for prediction logic
    return {"prediction": f"example_result {data}"}