from flask import Flask, url_for, redirect, render_template, request, session
from random import shuffle
from database import *
import os


def start_quiz(quiz_id):
    session['quiz_id'] = quiz_id
    session['points'] = 0
    session['last_quest'] = 1

def set_quest(question:tuple):
    print(question)
    id = question[0]
    quest = question[1]
    correct_verb = question[2]
    incorrect_verb = question[3].split('|')
    incorrect_verb.append(correct_verb)
    shuffle(incorrect_verb)
    length = len(incorrect_verb)
    return render_template('test.html', quest=quest, quiz_id=id, answers=incorrect_verb, length=length)


def index():
    if request.method == 'GET':
        victors = db.execute(SELECT+'victor')
        return render_template('index.html', victors=victors)
    if request.method == 'POST':
        quiz_id = request.form.get('quiz_id')
        start_quiz(quiz_id)
        return redirect(url_for('test'))

def test():
    print(session['quiz_id'])
    next_quest = db.execute_data(NEXT_QUESTION_ID,(session['last_quest'],session['quiz_id']))
    return set_quest(next_quest[0])


db = DB()
folder = os.getcwd()
files_folder = os.path.join(folder, 'src')
app = Flask(__name__, template_folder=files_folder, static_folder=files_folder)
app.config['SECRET_KEY'] = 'OOOO0'
app.add_url_rule('/', 'index', index, methods=['GET', 'POST'])
app.add_url_rule('/test', 'test', test, methods=['GET', 'POST'])

if __name__ == "__main__":
    app.run()