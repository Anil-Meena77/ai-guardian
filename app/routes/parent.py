from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user

parent_bp = Blueprint('parent', __name__)

# Parent Role Check
@parent_bp.before_request
def require_parent():
    if not current_user.is_authenticated or current_user.role != 'parent':
        return redirect(url_for('main.index'))

@parent_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template('parent/dashboard.html')

@parent_bp.route('/reports')
@login_required
def reports():
    return render_template('parent/reports.html')

@parent_bp.route('/settings')
@login_required
def settings():
    return render_template('parent/settings.html')