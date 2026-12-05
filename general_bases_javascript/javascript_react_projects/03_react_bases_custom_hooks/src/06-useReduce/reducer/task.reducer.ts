import * as z from "zod";

interface Todo {
    id: number;
    text: string;
    completed: boolean;
}

interface TaskState {
    todos: Todo[];
    length: number;
    completed: number;
    pending: number;
}

export type TaskAction =
    | { type: 'ADD_TODO', payload: string }
    | { type: 'TOGGLE_TODO', payload: number }
    | { type: 'DELETE_TODO', payload: number }

export const getTaskInitialState = (): TaskState => {
    const localStorageState = localStorage.getItem('task-state')

    if (!localStorageState){
        return {
            todos: [],
            length: 0,
            completed: 0,
            pending: 0
        }
    }

    return JSON.parse(localStorageState)    
}

export const TaskReducer = (state: TaskState, action: TaskAction): TaskState => {
    switch(action.type){
        case 'ADD_TODO': {
            const newToDo: Todo = {
                id: Date.now(),
                text: action.payload.trim(),
                completed: false,

            }            
            return {
                ... state, 
                todos: [... state.todos, newToDo],
                length: state.length + 1,
                pending: state.pending + 1
            }
        }
        case 'TOGGLE_TODO': {

            const updatedTodo = state.todos.map(todo => {
            if (todo.id === action.payload) {
                return { ...todo, completed: !todo.completed }
            }
            return todo
        })
            return {
                ... state,
                todos: updatedTodo,
                completed: updatedTodo.filter(todo => todo.completed).length,
                pending: updatedTodo.filter(todo => !todo.completed).length
            }
        }
        case 'DELETE_TODO':
            const currentTodos = state.todos.filter((todo) => todo.id !== action.payload)

            return {
            ... state,
            todos: currentTodos,
            length: currentTodos.length,
            completed: currentTodos.filter(todo => todo.completed).length,
            pending: currentTodos.filter(todo => !todo.completed).length
        }            
        default:
            return state                                    
    }
}