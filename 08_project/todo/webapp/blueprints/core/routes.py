from flask import Blueprint, url_for, redirect, render_template

core = Blueprint('core', __name__, template_folder="templates")

@core.route('/')
def index():
    return render_template("core/index.html")

@core.app_template_filter()
def get_user_firstname(name):
    return name.split('@')[0]