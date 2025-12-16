from flask import Blueprint, render_template, request, flash, jsonify, json, redirect, url_for
from flask_login import login_user, login_required, logout_user, current_user
from .models import Ticket, User
from . import db

views = Blueprint('views', __name__)

@views.route('/', methods=['GET', 'POST'])
@login_required
def home():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        priority = request.form.get('priority')

        if len(title) < 1:
            flash('Title is too short!', category='error')
        elif len(description) < 1:
            flash('Description is too short!', category='error')
        else:
            new_ticket = Ticket(title=title, description=description, priority=priority, user_id=current_user.id)
            db.session.add(new_ticket)
            db.session.commit()
            flash('Ticket created!', category='success')
    return render_template("home.html", user=current_user)

@views.route('/delete-ticket', methods=['POST'])
def delete_ticket():
    ticket = json.loads(request.data)
    ticketId = ticket['ticketId']
    ticket = Ticket.query.get(ticketId)
    if ticket:
        if ticket.user_id == current_user.id:
            db.session.delete(ticket)
            db.session.commit()
    return jsonify({})

@views.route('/admin')
@login_required
def admin_dashboard():
    if current_user.role != 'Admin':
        flash('Access denied. Admins only.', category='error')
        return redirect(url_for('views.home'))
    
    tickets = Ticket.query.all()
    return render_template("admin.html", user=current_user, tickets=tickets)

@views.route('/update-ticket/<int:ticket_id>', methods=['POST'])
@login_required
def update_ticket(ticket_id):
    if current_user.role != 'Admin':
        flash('Access denied.', category='error')
        return redirect(url_for('views.home'))
    
    ticket = Ticket.query.get(ticket_id)
    if ticket:
        new_status = request.form.get('status')
        ticket.status = new_status
        db.session.commit()
        flash('Ticket updated!', category='success')
    
    return redirect(url_for('views.admin_dashboard'))
    