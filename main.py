from flask import Flask, redirect, url_for, request
import stripe

app = Flask(__name__)
stripe.api_key = "sk_test_your_real_key_here"  # ← Remplacez par votre clé réelle

@app.route('/')
def home():
    return """
        <h1>AI Generator</h1>
        <a href="/checkout">S'abonner (€5/mois)</a>
    """

@app.route('/checkout')
def checkout():
    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=[{"price": "price_1Pbyour_price_id_here", "quantity": 1}],
        mode="subscription",
        success_url="https://my-ai-generator.onrender.com/success?session_id={CHECKOUT_SESSION_ID}",
        cancel_url="https://my-ai-generator.onrender.com/",
    )
    return redirect(url_for("success", session_id=session.id))

@app.route('/success')
def success():
    session_id = request.args.get('session_id')
    session = stripe.checkout.Session.retrieve(session_id)
    if session.payment_status == "paid":
        return "<h1>Merci ! Votre abonnement est activé.</h1>"
    return "<h1>Paiement échoué.</h1>"

if __name__ == "__main__":
    app.run()

