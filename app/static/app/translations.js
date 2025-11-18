const translations = {
  fr: {
    // Navigation
    'Accueil': 'Accueil',
    'À propos': 'À propos',
    'Programmes': 'Programmes',
    'Actualités': 'Actualités',
    'Recherche': 'Recherche',
    'Partenaires': 'Partenaires',
    'Contact': 'Contact',
    'Mon Espace': 'Mon Espace',
    'Déconnexion': 'Déconnexion',
    'Connexion': 'Connexion',
    "S'inscrire": "S'inscrire",
    
    // Home
    'Bienvenue à l\'ENSEA': 'Bienvenue à l\'ENSEA',
    'Rejoignez l\'excellence en statistique et économie appliquée. Inscrivez-vous dès maintenant au concours d\'entrée 2025 et façonnez votre avenir.': 'Rejoignez l\'excellence en statistique et économie appliquée. Inscrivez-vous dès maintenant au concours d\'entrée 2025 et façonnez votre avenir.',
    'S\'inscrire maintenant': 'S\'inscrire maintenant',
    'Découvrir l\'école': 'Découvrir l\'école',
    'Nos programmes': 'Nos programmes',
    '60+ ans d\'excellence': '60+ ans d\'excellence',
    '95% d\'insertion': '95% d\'insertion',
    'Diplôme reconnu': 'Diplôme reconnu',
    'Années d\'excellence': 'Années d\'excellence',
    'Diplômés': 'Diplômés',
    'Taux d\'insertion': 'Taux d\'insertion',
    'Pourquoi choisir l\'ENSEA ?': 'Pourquoi choisir l\'ENSEA ?',
    'Formation d\'excellence': 'Formation d\'excellence',
    'Des programmes reconnus internationalement en statistique, économie appliquée et analyse de données.': 'Des programmes reconnus internationalement en statistique, économie appliquée et analyse de données.',
    'Enseignants qualifiés': 'Enseignants qualifiés',
    'Une équipe pédagogique expérimentée et des professionnels du secteur.': 'Une équipe pédagogique expérimentée et des professionnels du secteur.',
    'Insertion professionnelle': 'Insertion professionnelle',
    'Partenariats avec les grandes entreprises et accompagnement carrière.': 'Partenariats avec les grandes entreprises et accompagnement carrière.',
    'Rayonnement international': 'Rayonnement international',
    'Programmes d\'échanges et coopérations avec des universités étrangères.': 'Programmes d\'échanges et coopérations avec des universités étrangères.',
    'Inscriptions ouvertes !': 'Inscriptions ouvertes !',
    'Ne manquez pas votre chance de rejoindre la prochaine promotion. Les places sont limitées !': 'Ne manquez pas votre chance de rejoindre la prochaine promotion. Les places sont limitées !',
    'Commencer mon inscription': 'Commencer mon inscription',
    'Déjà inscrit ? Se connecter': 'Déjà inscrit ? Se connecter',
    'Date limite': 'Date limite',
    'Frais de dossier': 'Frais de dossier',
    'Début concours': 'Début concours',
    
    // Footer
    'École Nationale Supérieure de Statistique et d\'Économie Appliquée': 'École Nationale Supérieure de Statistique et d\'Économie Appliquée',
    'Excellence en ingénierie depuis 1965': 'Excellence en ingénierie depuis 1965',
    'Liens rapides': 'Liens rapides',
    'Inscription': 'Inscription',
    'Recherche dossier': 'Recherche dossier',
    'Statistiques': 'Statistiques',
    'Suivez-nous': 'Suivez-nous',
  },
  en: {
    // Navigation
    'Accueil': 'Home',
    'À propos': 'About',
    'Programmes': 'Programs',
    'Actualités': 'News',
    'Recherche': 'Research',
    'Partenaires': 'Partners',
    'Contact': 'Contact',
    'Mon Espace': 'My Space',
    'Déconnexion': 'Logout',
    'Connexion': 'Login',
    "S'inscrire": "Register",
    
    // Home
    'Bienvenue à l\'ENSEA': 'Welcome to ENSEA',
    'Rejoignez l\'excellence en statistique et économie appliquée. Inscrivez-vous dès maintenant au concours d\'entrée 2025 et façonnez votre avenir.': 'Join excellence in statistics and applied economics. Register now for the 2025 entrance exam and shape your future.',
    'S\'inscrire maintenant': 'Register Now',
    'Découvrir l\'école': 'Discover the School',
    'Nos programmes': 'Our Programs',
    '60+ ans d\'excellence': '60+ Years of Excellence',
    '95% d\'insertion': '95% Employment Rate',
    'Diplôme reconnu': 'Recognized Degree',
    'Années d\'excellence': 'Years of Excellence',
    'Diplômés': 'Graduates',
    'Taux d\'insertion': 'Employment Rate',
    'Pourquoi choisir l\'ENSEA ?': 'Why Choose ENSEA?',
    'Formation d\'excellence': 'Excellence in Training',
    'Des programmes reconnus internationalement en statistique, économie appliquée et analyse de données.': 'Internationally recognized programs in statistics, applied economics and data analysis.',
    'Enseignants qualifiés': 'Qualified Teachers',
    'Une équipe pédagogique expérimentée et des professionnels du secteur.': 'An experienced teaching team and industry professionals.',
    'Insertion professionnelle': 'Professional Integration',
    'Partenariats avec les grandes entreprises et accompagnement carrière.': 'Partnerships with major companies and career support.',
    'Rayonnement international': 'International Reach',
    'Programmes d\'échanges et coopérations avec des universités étrangères.': 'Exchange programs and cooperation with foreign universities.',
    'Inscriptions ouvertes !': 'Registration Open!',
    'Ne manquez pas votre chance de rejoindre la prochaine promotion. Les places sont limitées !': 'Don\'t miss your chance to join the next class. Places are limited!',
    'Commencer mon inscription': 'Start My Registration',
    'Déjà inscrit ? Se connecter': 'Already Registered? Login',
    'Date limite': 'Deadline',
    'Frais de dossier': 'Application Fee',
    'Début concours': 'Exam Start',
    
    // Footer
    'École Nationale Supérieure de Statistique et d\'Économie Appliquée': 'National School of Statistics and Applied Economics',
    'Excellence en ingénierie depuis 1965': 'Excellence in engineering since 1965',
    'Liens rapides': 'Quick Links',
    'Inscription': 'Registration',
    'Recherche dossier': 'Search File',
    'Statistiques': 'Statistics',
    'Suivez-nous': 'Follow Us',
  }
};

function translatePage(lang) {
  document.querySelectorAll('[data-translate]').forEach(element => {
    const key = element.getAttribute('data-translate');
    if (translations[lang] && translations[lang][key]) {
      element.textContent = translations[lang][key];
    }
  });
  localStorage.setItem('language', lang);
}

function initTranslation() {
  const savedLang = localStorage.getItem('language') || 'fr';
  const langSelector = document.getElementById('langSelector');
  if (langSelector) {
    langSelector.value = savedLang;
    translatePage(savedLang);
  }
}

window.addEventListener('DOMContentLoaded', initTranslation);
