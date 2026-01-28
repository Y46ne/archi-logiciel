from flask import jsonify, abort, make_response, request, url_for
from .app import app
from .models import tasks, get_all, get_by_id, to_json



######### VUE JSON #############

@app.route('/todo/api/v1.0/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    for task in tasks:
        if task['id'] == task_id:
            return jsonify({'task': make_public_task(task)})
    abort(404)


def make_public_task(task):
    new_task = {}
    for field in task:
        if field == 'id':
            new_task['uri'] = url_for('get_task', task_id=task['id'],
                                      _external=True)
        else:
            new_task[field] = task[field]
    return new_task


@app.route('/todo/api/v1.0/tasks', methods=['GET'])
def get_tasks():
    public_tasks = [make_public_task(task) for task in tasks]
    return jsonify({'tasks': public_tasks})



@app.route('/todo/api/v1.0/tasks', methods=['POST'])
def create_task():
    # vérification des données reçues
    if not request.json or not 'title' in request.json or not 'description' in request.json:
        return {'error': 'Bad request'}, 400

    # construction de la nouvelle tâche
    if tasks == []:
        new_id = 1
    else:
        new_id = tasks[-1]['id'] + 1

    task = {
        'id': new_id,
        'title': request.json['title'],
        'description': request.json.get('description', ""),
        'done': request.json.get('done', False),
    }

    # ajout de la nouvelle tâche aux tâches existantes
    tasks.append(task)
    #retour de la nouvelle tâche avec son uri 201 indique qu’une ressource a été créée
    return jsonify ({'task': make_public_task(task)}), 201


@app.errorhandler (404)
def not_found ( error ):
    return make_response ( jsonify ( { 'error': 'Not found' } ), 404)

@app.errorhandler (400)
def bad_request ( error ):
    return make_response ( jsonify ( { 'error': 'Bad request' } ), 400)

@app.route('/todo/api/v1.0/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    # Recherche de la tâche à modifier avec son id
    task = None
    for taski in tasks:
        if taski['id'] == task_id:
            task = taski
            break

    # la tâche avec cette id n'existe pas
    if task is None:
        abort(404)

    # la requête n'est pas au format json
    if not request.json:
        abort(400)

    # Verification des types
    if 'title' in request.json and not isinstance(request.json['title'], str):
        abort(400)

    if 'description' in request.json and not isinstance(request.json['description'], str):
        abort(400)

    if 'done' in request.json and not isinstance(request.json['done'], bool):
        abort(400)

    # modification des champs de la tâche
    task['title'] = request.json.get('title', task['title'])
    task['description'] = request.json.get('description', task['description'])
    task['done'] = request.json.get('done', task['done'])

    # retour de la tâche modifiée
    return jsonify({'task': make_public_task(task)})

@app.route('/todo/api/v1.0/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = []
    for t in tasks:
        if t['id'] == task_id:
            task.append(t)
    if len(task) == 0:
        abort(404)
    tasks.remove(task[0])
    return jsonify({'result': True})

###########################################




######### VUE QUESTIONNAIRE #############

def make_public_questionnaire(questionnaire):
    new_q = to_json(questionnaire)
    new_q['uri'] = url_for('get_questionnaire', qu_id=new_q['id'], _external=True)
    del new_q['id']
    return new_q

@app.route('/todo/api/v1.0/questionnaires/<int:qu_id>', methods=['GET'])
def get_questionnaire(qu_id):
    q = get_by_id(qu_id)
    if q is None:
        abort(404)
    return jsonify({'questionnaire': make_public_questionnaire(q)})

@app.route('/todo/api/v1.0/questionnaires', methods=['GET'])
def get_questionnaires():
    questionnaires = get_all()
    return jsonify({'questionnaires': [make_public_questionnaire(q) for q in questionnaires]})


######### VUE QUESTIONS #############

def make_public_question(question):
    return {
        'id': question.getID(),
        'enonce': question.enonce
    }

@app.route('/todo/api/v1.0/questionnaires/<int:qu_id>/questions', methods=['GET'])
def get_questions(qu_id):
    q = get_by_id(qu_id)
    if q is None:
        abort(404)
    questions = q.get_question()
    return jsonify({'questions': [make_public_question(qst) for qst in questions]})

@app.route('/todo/api/v1.0/questionnaires/<int:qu_id>/questions/<int:q_id>', methods=['GET'])
def get_question(qu_id, q_id):
    q = get_by_id(qu_id)
    if q is None:
        abort(404)
    
    questions = q.get_question()
    for qst in questions:
        if qst.getID() == q_id:
            return jsonify({'question': make_public_question(qst)})
    abort(404)

@app.route('/todo/api/v1.0/questionnaires/<int:qu_id>/questions', methods=['POST'])
def create_question(qu_id):
    q = get_by_id(qu_id)
    if q is None:
        abort(404)
    
    if not request.json or 'enonce' not in request.json:
        abort(400)
    
    enonce = request.json['enonce']
    q.ajouter_question(enonce)
    
    new_question = q.get_question()[-1]
    return jsonify({'question': make_public_question(new_question)}), 201

@app.route('/todo/api/v1.0/questionnaires/<int:qu_id>/questions/<int:q_id>', methods=['PUT'])
def update_question(qu_id, q_id):
    q = get_by_id(qu_id)
    if q is None:
        abort(404)
    
    questions = q.get_question()
    question = None
    for qst in questions:
        if qst.getID() == q_id:
            question = qst
            break
    
    if question is None:
        abort(404)
    
    if not request.json:
        abort(400)
    
    if 'enonce' in request.json and not isinstance(request.json['enonce'], str):
        abort(400)
    
    if 'enonce' in request.json:
        question.enonce = request.json['enonce']
    
    return jsonify({'question': make_public_question(question)})

@app.route('/todo/api/v1.0/questionnaires/<int:qu_id>/questions/<int:q_id>', methods=['DELETE'])
def delete_question(qu_id, q_id):
    q = get_by_id(qu_id)
    if q is None:
        abort(404)
    
    q.supprimer_question(q_id)
    return jsonify({'result': True})

