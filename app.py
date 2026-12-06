from flask import Flask, render_template, request, redirect, url_for, flash
from modules.database import Database
from modules.events import EventService
from modules.users import UserService
from modules.notifications import NotificationManager, ConsoleListener
from modules.registrations import RegistrationService
from modules.reports import ReportService

def create_app(db=None):
    app=Flask(__name__); app.secret_key="dev-secret-change-for-production"
    db=db or Database("campus_events.db"); db.initialize()
    notifier=NotificationManager(); notifier.subscribe(ConsoleListener())
    services={"events":EventService(db),"users":UserService(db),
              "registrations":RegistrationService(db,notifier),"reports":ReportService(db)}
    app.extensions["services"]=services
    @app.get("/")
    def index(): return render_template("index.html",events=services["events"].list_events(),summary=services["reports"].summary())
    @app.post("/events")
    def create_event():
        try: services["events"].create(request.form.get("title",""),request.form.get("date","")); flash("Event created successfully.")
        except ValueError as e: flash(str(e))
        return redirect(url_for("index"))
    @app.post("/events/<int:event_id>/register")
    def register(event_id):
        try:
            uid=services["users"].get_or_create(request.form.get("student_name",""))
            services["registrations"].register(uid,event_id); flash("Registration successful.")
        except ValueError as e: flash(str(e))
        return redirect(url_for("index"))
    @app.get("/health")
    def health(): return {"status":"ok"}
    return app

if __name__=="__main__": create_app().run(debug=True)
