from contextlib import closing

import mysql.connector
from mysql.connector import Error
from flask import current_app


def _get_connection():
	return mysql.connector.connect(
		host=current_app.config['DATABASE_HOST'],
		port=current_app.config['DATABASE_PORT'],
		user=current_app.config['DATABASE_USER'],
		password=current_app.config['DATABASE_PASSWORD'],
		database=current_app.config['DATABASE_NAME'],
	)


def _row_to_student(row):
	if row is None:
		return None

	return {
		'id': row[0],
		'nome': row[1],
		'email': row[2],
		'data_nascimento': row[3].isoformat() if hasattr(row[3], 'isoformat') else row[3],
	}


def list_students():
	with closing(_get_connection()) as connection:
		with closing(connection.cursor()) as cursor:
			cursor.execute('SELECT id, nome, email, data_nascimento FROM alunos_id ORDER BY id')
			rows = cursor.fetchall()

	return [_row_to_student(row) for row in rows]


def get_student_by_id(student_id):
	with closing(_get_connection()) as connection:
		with closing(connection.cursor()) as cursor:
			cursor.execute(
				'SELECT id, nome, email, data_nascimento FROM alunos_id WHERE id = %s',
				(student_id,),
			)
			row = cursor.fetchone()

	return _row_to_student(row)


def create_student(data):
	try:
		with closing(_get_connection()) as connection:
			with closing(connection.cursor()) as cursor:
				cursor.execute(
					'''
					INSERT INTO alunos_id (nome, email, data_nascimento)
					VALUES (%s, %s, %s)
					''',
					(data['nome'], data['email'], data['data_nascimento']),
				)
				connection.commit()
				student_id = cursor.lastrowid

			with closing(connection.cursor()) as cursor:
				cursor.execute(
					'SELECT id, nome, email, data_nascimento FROM alunos_id WHERE id = %s',
					(student_id,),
				)
				row = cursor.fetchone()

		return _row_to_student(row)
	except KeyError as error:
		raise ValueError(f'Campo obrigatório ausente: {error.args[0]}') from error
	except Error as error:
		raise ValueError(str(error)) from error


def update_student(student_id, data):
	fields = []
	values = []

	if 'nome' in data:
		fields.append('nome = %s')
		values.append(data['nome'])
	if 'email' in data:
		fields.append('email = %s')
		values.append(data['email'])
	if 'data_nascimento' in data:
		fields.append('data_nascimento = %s')
		values.append(data['data_nascimento'])

	if not fields:
		return get_student_by_id(student_id)

	values.append(student_id)

	try:
		with closing(_get_connection()) as connection:
			with closing(connection.cursor()) as cursor:
				cursor.execute('SELECT id FROM alunos_id WHERE id = %s', (student_id,))
				if cursor.fetchone() is None:
					return None

				cursor.execute(
					f'UPDATE alunos_id SET {", ".join(fields)} WHERE id = %s',
					values,
				)
				connection.commit()

			with closing(connection.cursor()) as cursor:
				cursor.execute(
					'SELECT id, nome, email, data_nascimento FROM alunos_id WHERE id = %s',
					(student_id,),
				)
				row = cursor.fetchone()

		return _row_to_student(row)
	except Error as error:
		raise ValueError(str(error)) from error


def delete_student(student_id):
	with closing(_get_connection()) as connection:
		with closing(connection.cursor()) as cursor:
			cursor.execute('DELETE FROM alunos_id WHERE id = %s', (student_id,))
			deleted = cursor.rowcount > 0
			connection.commit()

	return deleted
