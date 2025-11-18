import sqlite3
import os

# Connexion à la base de données
conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

# Créer un fichier HTML pour visualiser les tables
html = """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tables SQLite3 - ENSEA</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: Arial, sans-serif; background: #f5f5f5; padding: 20px; }
        .container { max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #0ea5e9; margin-bottom: 30px; text-align: center; }
        h2 { color: #0c4a6e; margin: 30px 0 15px 0; padding-bottom: 10px; border-bottom: 2px solid #0ea5e9; }
        table { width: 100%; border-collapse: collapse; margin-bottom: 30px; }
        th { background: #0ea5e9; color: white; padding: 12px; text-align: left; }
        td { padding: 10px; border-bottom: 1px solid #e5e7eb; }
        tr:hover { background: #f1f5f9; }
        .badge { padding: 5px 10px; border-radius: 5px; font-size: 12px; font-weight: bold; }
        .badge-pending { background: #fed7aa; color: #92400e; }
        .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-bottom: 30px; }
        .stat-card { background: #f0f9ff; padding: 20px; border-radius: 8px; text-align: center; }
        .stat-card h3 { font-size: 36px; color: #0ea5e9; margin-bottom: 5px; }
        .stat-card p { color: #64748b; }
    </style>
</head>
<body>
    <div class="container">
        <h1>📊 Base de Données SQLite3 - ENSEA</h1>
"""

# Statistiques
cursor.execute('SELECT COUNT(*) FROM app_registration')
total = cursor.fetchone()[0]

cursor.execute('SELECT COUNT(*) FROM app_registration WHERE status="PENDING"')
pending = cursor.fetchone()[0]

cursor.execute('SELECT COUNT(*) FROM app_registration WHERE status="VALIDATED"')
validated = cursor.fetchone()[0]

html += f"""
        <div class="stats">
            <div class="stat-card">
                <h3>{total}</h3>
                <p>Total Inscriptions</p>
            </div>
            <div class="stat-card">
                <h3>{pending}</h3>
                <p>En Attente</p>
            </div>
            <div class="stat-card">
                <h3>{validated}</h3>
                <p>Validées</p>
            </div>
        </div>
"""

# Liste des tables
cursor.execute('SELECT name FROM sqlite_master WHERE type="table"')
tables = cursor.fetchall()

html += "<h2>📋 Liste des Tables</h2><ul>"
for table in tables:
    html += f"<li><strong>{table[0]}</strong></li>"
html += "</ul>"

# Table app_registration
html += "<h2>👥 Table: app_registration</h2>"
cursor.execute('SELECT id, first_name, last_name, email, phone, concours, status, created_at FROM app_registration ORDER BY created_at DESC')
rows = cursor.fetchall()

html += """
<table>
    <thead>
        <tr>
            <th>ID</th>
            <th>Prénom</th>
            <th>Nom</th>
            <th>Email</th>
            <th>Téléphone</th>
            <th>Concours</th>
            <th>Statut</th>
            <th>Date</th>
        </tr>
    </thead>
    <tbody>
"""

for row in rows:
    status_class = 'badge-pending' if row[6] == 'PENDING' else 'badge-validated'
    status_text = 'En attente' if row[6] == 'PENDING' else 'Validé'
    html += f"""
        <tr>
            <td><strong>{row[0]}</strong></td>
            <td>{row[1]}</td>
            <td>{row[2]}</td>
            <td>{row[3]}</td>
            <td>{row[4]}</td>
            <td>{row[5]}</td>
            <td><span class="badge {status_class}">{status_text}</span></td>
            <td>{row[7][:19]}</td>
        </tr>
    """

html += """
    </tbody>
</table>
    </div>
</body>
</html>
"""

# Sauvegarder le fichier HTML
with open('tables_visualisation.html', 'w', encoding='utf-8') as f:
    f.write(html)

conn.close()

print("[OK] Fichier cree: tables_visualisation.html")
print("Ouvrez ce fichier dans votre navigateur pour voir les tables")
