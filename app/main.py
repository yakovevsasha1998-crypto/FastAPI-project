from fastapi import FastAPI,HTTPException
import uvicorn
from schemas import User,PutUsers,DeleteUsers,PatchUsers

users = []
user_id = 1

app = FastAPI()

@app.get('/hello',tags=['Приветствие'],summary='Ты тут приветсвуешься')
def get_hello():
    return 'Привет как тебя зовут?'

@app.get('/hello/{hello_your_name}',tags=['Приветсвует тебя'])
def get_hello_your_name(hello_your_name:str):
    if not hello_your_name:
        raise HTTPException(status_code=400,detail='Неверный тип данных')
    if len(hello_your_name) > 50:
        raise HTTPException(status_code=400,detail='Слишком длинное имя')
    return f'Hello {hello_your_name}'

@app.get('/all_users',tags=['Все пользователи'])
def get_all_users():
    return users

@app.post('/post_register',tags=['Вводишь свою небольшую информацию'])
def post_register(user:User):
    if user.age < 18:
        raise HTTPException(status_code=400,detail='Меньше 18 запрещено!')
    for i in users:
        if i['name'] == user.name:
            raise HTTPException(status_code=400,detail='Такой пользоватлеь уже сущесвует')
    global user_id  
    new_user = {
        'id':user_id,
        'name':user.name,
        'age':user.age,
        'description':user.description
    }
    
    users.append(new_user)
    user_id += 1
    return f'Пользователь:{user.name} успешно зарегестрирован'

@app.put('/put_user/{user_id}', tags=['Обновление пользователя'])
def put_user(user_id:int, puts: PutUsers):  # ✅ добавил user_id
    for i in users:
        if i['id'] == user_id:  # ← Этой строчки нет!
            i['name'] = puts.name
            i['age'] = puts.age
            i['description'] = puts.description
            return f'Пользователь успешно обновлен!'
    raise HTTPException(status_code=404, detail='Пользователь не найден!')

@app.delete('/delete/{user_id}', tags=['Удалить пользователя'])
def delete_users(user_id: int): 
    for index, i in enumerate(users):
        if i['id'] == user_id:
            users.pop(index)
            return f'Пользователь с id {user_id} успешно удален'
    raise HTTPException(status_code=404, detail='Пользователь не найден')

@app.patch('/patch/{user_id}',tags=['Обновить данные пользователя'])
def patch_users(user_id:int,user:PatchUsers):
    for i in users:
        if i['id'] == user_id:
            if user.name is not None:
                i['name'] = user.name
            if user.age is not None:
                i['age'] = user.age
            if user.description is not None:
                i['description'] = user.description
            
            return {'message': f'Пользователь с id {user_id} частично обновлен', 'user': user}
    raise HTTPException(status_code=404, detail='Пользователь не найден')
            
        

