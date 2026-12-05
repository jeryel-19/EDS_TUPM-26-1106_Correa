
# =========================================
# 1. IMPORTS
# =========================================

from flask import (
    Flask,
    render_template,
    redirect,
    url_for,
    request,
    flash,
    send_from_directory
)

from flask_login import (
    LoginManager,
    login_user,
    login_required,
    logout_user,
    current_user
)

from flask_wtf.csrf import CSRFProtect
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from PIL import Image

import os
import uuid

from forms import RegisterForm, LoginForm
from models import db, User, Student
from analysis import (
    run_analysis,
    create_all_visualizations,
    GRAPH_FOLDER,
    ANIMATION_FOLDER
)


# =========================================
# 2. APPLICATION CONFIGURATION
# =========================================

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)

secret_key = os.environ.get("SECRET_KEY")

if not secret_key:
    raise RuntimeError("SECRET_KEY environment variable is not set.")

app.config["SECRET_KEY"] = secret_key

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///" + os.path.join(app.instance_path, "app.db")
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

app.config["UPLOAD_FOLDER"] = os.path.join(
    app.static_folder,
    "uploads"
)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(app.instance_path, exist_ok=True)
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)


# =========================================
# 3. INITIALIZE EXTENSIONS
# =========================================

db.init_app(app)

csrf = CSRFProtect(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
login_manager.login_message = "Please log in to access this page."


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# =========================================
# 4. HOME PAGE
# =========================================

@app.route("/")
def home():
    return render_template("home.html")


# =========================================
# 5. ABOUT PAGE
# =========================================

@app.route("/about")
def about():
    return render_template("about.html")


# =========================================
# 6. CONTACT PAGE
# =========================================

@app.route("/contact")
def contact():
    return render_template("contact.html")


# =========================================
# 7. REGISTER
# =========================================

@app.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = RegisterForm()

    if form.validate_on_submit():
        email = form.email.data.strip().lower()

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("An account with this email already exists.", "danger")
            return render_template("register.html", form=form)

        hashed_password = generate_password_hash(form.password.data)

        new_user = User(
            email=email,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful. You can now log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html", form=form)


# =========================================
# 8. LOGIN
# =========================================

@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("dashboard"))

    form = LoginForm()

    if form.validate_on_submit():
        email = form.email.data.strip().lower()

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, form.password.data):
            login_user(user)

            flash("Welcome back!", "success")

            next_page = request.args.get("next")

            if next_page and next_page.startswith("/"):
                return redirect(next_page)

            return redirect(url_for("dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("login.html", form=form)


# =========================================
# 9. LOGOUT
# =========================================

@app.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()

    flash("You have successfully logged out.", "success")

    return redirect(url_for("logout_success"))


@app.route("/logout-success")
def logout_success():
    return render_template("logout.html")


# =========================================
# 10. DASHBOARD
# =========================================

@app.route("/dashboard", methods=["GET", "POST"])
@login_required
def dashboard():
    try:
        results = run_analysis()

        if request.method == "POST":
            create_all_visualizations(results["data"])
            flash("Analysis and visualizations updated successfully.", "success")

        return render_template(
            "dashboard.html",
            statistics=results["statistics"],
            correlation=results["correlation"].round(3).to_dict(),
            comparison=results["comparison"].round(2).to_dict(orient="index"),
            outlier_count=len(results["outliers"]),
            cleaning_summary=results["cleaning_summary"],
            filtering_summary=results["filtering_summary"],
            data_preview=results["data"].head(10).to_dict(orient="records"),
            total_records=len(results["data"])
        )

    except FileNotFoundError:
        app.logger.exception("Dataset file was not found.")
        flash("The dataset file could not be found.", "danger")

    except (KeyError, ValueError):
        app.logger.exception("There was an issue processing the dataset.")
        flash("The dataset could not be processed. Please check its contents.", "danger")

    except Exception:
        app.logger.exception("An unexpected analysis error occurred.")
        flash("An unexpected error occurred while running the analysis.", "danger")

    return redirect(url_for("home"))


# =========================================
# 11. PROTECTED ANALYSIS FILES
# =========================================

@app.route("/analysis-files/<folder>/<path:filename>")
@login_required
def analysis_files(folder, filename):

    allowed_folders = {
        "graphs": GRAPH_FOLDER,
        "animations": ANIMATION_FOLDER
    }

    if folder not in allowed_folders:
        return "File not found.", 404

    return send_from_directory(
        allowed_folders[folder],
        filename
    )


# =========================================
# 12. STUDENTS PAGE
# =========================================

@app.route("/students")
@login_required
def students():
    all_students = Student.query.all()

    return render_template(
        "students.html",
        students=all_students
    )


# =========================================
# 13. ADD STUDENT
# =========================================

@app.route("/add_student", methods=["POST"])
@login_required
def add_student():

    if current_user.role != "admin":
        flash("You are not authorized to add students.", "danger")
        return redirect(url_for("students"))

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()

    if not name or not email:
        flash("Please provide both name and email.", "danger")
        return redirect(url_for("students"))

    new_student = Student(
        name=name,
        email=email
    )

    db.session.add(new_student)
    db.session.commit()

    flash("Student added successfully.", "success")

    return redirect(url_for("students"))


# =========================================
# 14. DELETE STUDENT
# =========================================

@app.route("/delete_student/<int:id>", methods=["POST"])
@login_required
def delete_student(id):

    if current_user.role != "admin":
        flash("You are not authorized to delete students.", "danger")
        return redirect(url_for("students"))

    student = db.session.get(Student, id)

    if student:
        db.session.delete(student)
        db.session.commit()

        flash("Student deleted successfully.", "success")
    else:
        flash("Student not found.", "danger")

    return redirect(url_for("students"))


# =========================================
# 15. PROFILE
# =========================================

@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():

    if request.method == "POST":
        display_name = request.form.get("display_name", "").strip()

        if display_name:
            current_user.display_name = display_name

        image = request.files.get("profile_image")

        if image and image.filename:
            filename = secure_filename(image.filename)
            extension = os.path.splitext(filename)[1].lower()

            allowed_extensions = [".jpg", ".jpeg", ".png", ".webp"]

            if extension not in allowed_extensions:
                flash("Please upload a JPG, PNG, or WEBP image.", "danger")
                return redirect(url_for("profile"))

            try:
                image_data = Image.open(image)
                image_data.verify()

                image.seek(0)

                new_filename = f"{uuid.uuid4().hex}{extension}"

                image_path = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    new_filename
                )

                image_data = Image.open(image)
                image_data.thumbnail((500, 500))
                image_data.save(image_path)

                current_user.image_filename = new_filename

            except Exception:
                flash("The uploaded image is invalid.", "danger")
                return redirect(url_for("profile"))

        db.session.commit()

        flash("Profile updated successfully.", "success")

        return redirect(url_for("profile"))

    return render_template(
        "profile.html",
        user=current_user
    )


# =========================================
# 16. PAGE NOT FOUND
# =========================================

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


# =========================================
# 17. RUN APPLICATION
# =========================================

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True, port=5001)
