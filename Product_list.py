<h1>All Products</h1>

{% for p in products %}
<div style="border: 1px solid #ddd; padding: 12px; margin-bottom: 10px;">
    <h3>{{ p.name }}</h3>
    <p>Ksh {{ p.price }}</p>
    <p>{{ p.category.title }}</p>

    {% if p.image %}
        <img src="{{ p.image.url }}" width="150">
    {% endif %}
</div>
{% empty %}
<p>No products available.</p>
{% endfor %}