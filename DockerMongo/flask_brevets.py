"""
Replacement for RUSA ACP brevet time calculator
(see https://rusa.org/octime_acp.html)

"""

import flask
from flask import request, jsonify, render_template
import arrow  # Replacement for datetime, based on moment.js
import acp_times  # Brevet time calculations
import config
from pymongo import MongoClient
import os
import logging

mongo_host = os.environ.get("DB_PORT_27017_TCP_ADDR", "localhost")
client = MongoClient(mongo_host, 27017)
db = client.your_db_name


###
# Globals
###
app = flask.Flask(__name__)
CONFIG = config.configuration()
app.secret_key = CONFIG.SECRET_KEY

###
# Pages
###


@app.route("/")
@app.route("/index")
def index():
    app.logger.debug("Main page entry")
    return flask.render_template('calc.html')


@app.errorhandler(404)
def page_not_found(error):
    app.logger.debug("Page not found")
    flask.session['linkback'] = flask.url_for("index")
    return flask.render_template('404.html'), 404


###############
#
# AJAX request handlers
#   These return JSON, rather than rendering pages.
#
###############
@app.route("/_calc_times")
def _calc_times():
    """
    Calculates open/close times from kilometers, using rules
    described at https://rusa.org/octime_alg.html.
    Expects URL-encoded arguments: km (distance), distance (brevet distance),
    begin_date, and begin_time.
    """
    app.logger.debug("Got a JSON request")
    
    km = request.args.get('km', type=float)
    distance = request.args.get("distance", type=int)
    date_str = request.args.get("begin_date")
    time_str = request.args.get("begin_time")
    
    app.logger.debug(f"km={km}, distance={distance}, date={date_str}, time={time_str}")
    
    brevet_start = arrow.get(f"{date_str} {time_str}", "YYYY-MM-DD HH:mm").replace(microsecond=0, tzinfo='UTC').isoformat()
    
    open_time_str = acp_times.open_time(km, distance, brevet_start)
    close_time_str = acp_times.close_time(km, distance, brevet_start)
    
    result = {"open": open_time_str, "close": close_time_str}
    return flask.jsonify(status="success", result=result)

#############

@app.route("/submit", methods=['POST'])
def submit():
    if request.is_json:
        data = request.get_json()
        km_list = [str(item['km']) for item in data.get('controls', [])]
        open_list = [item['open'] for item in data.get('controls', [])]
        close_list = [item['close'] for item in data.get('controls', [])]
    else:
        km_list = request.form.getlist("km")
        open_list = request.form.getlist("open")
        close_list = request.form.getlist("close")
        
    if len(km_list) == 0:
        return "Error: No Control times to submit", 400
    
    inserted_count = 0

    for km, op, cl in zip(km_list, open_list, close_list):
        if km.strip() == "" or op.strip() == "" or cl.strip() == "":
            continue

        item_doc = {
            "km": km,
            "open": op,
            "close": cl
        }
        db.control_times.insert_one(item_doc)
        inserted_count += 1
    
    if inserted_count == 0:
        return jsonify(status="error", message="No valid control times to submit"), 400
    
    return jsonify(status="success", message=f"Inserted {inserted_count} control times")

@app.route("/display")
def display():
    _items = db.control_times.find()
    items = [item for item in _items]
    return render_template("display.html", items=items)


app.debug = CONFIG.DEBUG
if app.debug:
    app.logger.setLevel(logging.DEBUG)

if __name__ == "__main__":
    print("Opening for global access on port {}".format(CONFIG.PORT))
    app.run(port=CONFIG.PORT, host="0.0.0.0")
