from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user

child_bp = Blueprint('child', __name__)

# Child Role Check
@child_bp.before_request
def require_child():
    if not current_user.is_authenticated or current_user.role != 'child':
        return redirect(url_for('main.index'))

@child_bp.route('/')
@login_required
def hub():
    return render_template('child/hub.html')

@child_bp.route('/timer')
@login_required
def timer():
    return render_template('child/timer.html')