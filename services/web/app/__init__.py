import os
from flask import Flask, request, session, redirect
from werkzeug.exceptions import NotFound

from flask_session import Session
from .db import db


def create_app(test_config=None):
    # Serve static files in dev environment
    app_init_params = {}
    app_dev_environment = os.environ.get('FLASK_ENVIRONMENT') is not None and os.environ.get('FLASK_ENVIRONMENT') == 'dev'
    if app_dev_environment:
        if os.environ.get('FLASK_STATIC_URL_PATH') is not None:
            app_init_params['static_url_path'] = os.environ.get('FLASK_STATIC_URL_PATH')
        if os.environ.get('FLASK_STATIC_FOLDER') is not None:
            app_init_params['static_folder'] = os.environ.get('FLASK_STATIC_FOLDER')

    app = Flask(__name__, **app_init_params)

    app.config.from_prefixed_env()
    app.config.from_object("app.config.Config")

    if test_config is not None:
        # load the test config if passed in
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass

    # //server_session.app.session_interface.db.create_all()
    # Init Flask SQLAlchemy

    db.init_app(app)

    # Create and initialize the Flask-Session object AFTER `app` has been configured
    app.config["SESSION_SQLALCHEMY"] = db

    Session(app)

    @app.route("/health")
    def _app_health():
        return "OK"

    @app.route("/switch")
    def _app_switch():
        print('session config', session.get('session_config'))
        if request.args.get('js') is not None:
            session_config = session.get('session_config', {})
            session_config['js'] = request.args.get('js') != 'true'
            session['session_config'] = session_config

            return redirect('/')
        raise NotFound

    # Blueprint
    from . import api
    app.register_blueprint(api.bp)
    # app.register_blueprint(routes.bp)

    if app_dev_environment:
        # Send index html at any unmatched request
        @app.errorhandler(NotFound)
        def _not_found_handler(error):
            print("NOT FOUND ERROR", error)
            return app.send_static_file("index.html")

    return app
