
from flask import Blueprint, render_template, request, redirect, url_for, flash
from datetime import datetime, date
from sqlalchemy.exc import IntegrityError
from app.models import (
    db,
    Equipo,
    Mantenimiento,
    ESTADO_PENDIENTE,
    ESTADO_COMPLETADO
)

main = Blueprint('main', __name__)


def obtener_equipos_ordenados():
    """Obtiene los equipos ordenados por código."""
    return Equipo.query.order_by(Equipo.codigo).all()


def convertir_fecha(fecha):
    """Convierte una fecha en formato YYYY-MM-DD a date."""
    return datetime.strptime(fecha, '%Y-%m-%d').date()

@main.route('/')
def inicio():
    total_equipos = Equipo.query.count()

    total_mantenimientos = Mantenimiento.query.count()

    pendientes = Mantenimiento.query.filter_by(
        estado=ESTADO_PENDIENTE
    ).count()

    completados = Mantenimiento.query.filter_by(
        estado=ESTADO_COMPLETADO
    ).count()

    vencidos = Mantenimiento.query.filter(
        Mantenimiento.estado == ESTADO_PENDIENTE,
        Mantenimiento.fecha_programada < date.today()
    ).count()

    return render_template(
        'index.html',
        total_equipos=total_equipos,
        total_mantenimientos=total_mantenimientos,
        pendientes=pendientes,
        completados=completados,
        vencidos=vencidos
    )


@main.route('/equipos', methods=['GET', 'POST'])
def equipos():

    if request.method == 'POST':
        codigo = request.form.get('codigo', '').strip().upper()
        nombre = request.form.get('nombre', '').strip()
        area = request.form.get('area', '').strip()
        fecha = request.form.get('fecha_ultimo_mantenimiento', '')

        if not all([codigo, nombre, area, fecha]):
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('main.equipos'))

        try:
            fecha_convertida = convertir_fecha(fecha)
        except ValueError:
            flash('La fecha ingresada no es válida.', 'error')
            return redirect(url_for('main.equipos'))

        equipo = Equipo(
            codigo=codigo,
            nombre=nombre,
            area=area,
            fecha_ultimo_mantenimiento=fecha_convertida
        )

        db.session.add(equipo)

        try:
            db.session.commit()
            flash('Equipo registrado correctamente.', 'success')
        except IntegrityError:
            db.session.rollback()
            flash('Ya existe un equipo con ese código.', 'error')

        return redirect(url_for('main.equipos'))

    lista_equipos = obtener_equipos_ordenados()

    return render_template(
        'equipos.html',
        equipos=lista_equipos
    )

@main.route('/mantenimientos', methods=['GET', 'POST'])
def mantenimientos():

    if request.method == 'POST':
        equipo_id = request.form.get('equipo_id', type=int)
        fecha = request.form.get('fecha_programada', '')
        descripcion = request.form.get('descripcion', '').strip()

        if not equipo_id or not fecha or not descripcion:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('main.mantenimientos'))

        equipo = db.session.get(Equipo, equipo_id)

        if equipo is None:
            flash('El equipo seleccionado no existe.', 'error')
            return redirect(url_for('main.mantenimientos'))

        try:
            fecha_convertida = convertir_fecha(fecha)
        except ValueError:
            flash('La fecha ingresada no es válida.', 'error')
            return redirect(url_for('main.mantenimientos'))

        mantenimiento = Mantenimiento(
            equipo_id=equipo_id,
            fecha_programada=fecha_convertida,
            descripcion=descripcion,
            estado=ESTADO_PENDIENTE
        )

        db.session.add(mantenimiento)
        db.session.commit()

        flash('Mantenimiento programado correctamente.', 'success')
        return redirect(url_for('main.mantenimientos'))

    lista_equipos = obtener_equipos_ordenados()

    lista_mantenimientos = Mantenimiento.query.order_by(
        Mantenimiento.fecha_programada
    ).all()

    return render_template(
        'mantenimientos.html',
        equipos=lista_equipos,
        mantenimientos=lista_mantenimientos
    )


@main.route('/mantenimientos/<int:id>/completar', methods=['POST'])
def completar_mantenimiento(id):

    mantenimiento = db.session.get(Mantenimiento, id)

    if mantenimiento is None:
        flash('El mantenimiento solicitado no existe.', 'error')
        return redirect(url_for('main.mantenimientos'))

    mantenimiento.estado = ESTADO_COMPLETADO
    db.session.commit()

    flash('Mantenimiento marcado como completado.', 'success')

    return redirect(url_for('main.mantenimientos'))

@main.route('/seguimiento')
def seguimiento():
    hoy = date.today()

    filtro_estado = request.args.get('estado', 'Todos')

    consulta = Mantenimiento.query.join(Equipo)

    if filtro_estado == ESTADO_PENDIENTE:
        consulta = consulta.filter(
            Mantenimiento.estado == ESTADO_PENDIENTE,
            Mantenimiento.fecha_programada >= hoy
        )

    elif filtro_estado == ESTADO_COMPLETADO:
        consulta = consulta.filter(
            Mantenimiento.estado == ESTADO_COMPLETADO
        )

    elif filtro_estado == 'Vencido':
        consulta = consulta.filter(
            Mantenimiento.estado == ESTADO_PENDIENTE,
            Mantenimiento.fecha_programada < hoy
        )

    else:
        filtro_estado = 'Todos'

    lista_mantenimientos = consulta.order_by(
        Mantenimiento.fecha_programada
    ).all()

    return render_template(
        'seguimiento.html',
        mantenimientos=lista_mantenimientos,
        filtro_estado=filtro_estado,
        hoy=hoy
    )