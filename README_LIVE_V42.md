# TEP 4.2.0 — suivi en direct (Jeffrey Althot)
Conserve la V4.1.0 sans modification. Nouveau point d'entrée tep_research_v42.py.
Installation : python -m pip install -r requirements-algebre.txt
Lancement : python tep_research_v42.py --output recherche_live --continuous --budget 100 --timeout 30 --display all
Reprise : même commande, mêmes budget et timeout. Ctrl+C pour interrompre.
--display all : événements Python et événements métier en direct sur stderr ; summary : événements métier uniquement ; none : journal disque uniquement.
--trace-scope project (défaut) : code Python situé dans TEP_Core ; python : étend aux bibliothèques Python exécutées après activation du traceur. Très volumineux.
--steps N : nombre de tâches pour un essai sans --continuous.
Chaque processus écrit son propre JSONL, avec PID, numéro de séquence, heure locale avec décalage, thread, fichier, ligne, source, variables locales représentées par repr, valeurs de retour et exceptions. Les tâches, résultats, créations de branches et rapports sont enregistrés explicitement. Le stdout du worker reste réservé au protocole JSON.
Les journaux peuvent contenir des données sensibles et consommer beaucoup de disque. Les repr peuvent être abrégées par les objets eux-mêmes. Les opérations natives C et les instructions machine ne sont pas visibles. Les imports précédant l'activation ne sont pas tracés ; les processus tués peuvent perdre leur dernier événement. Aucun mécanisme de rotation automatique. Le traçage peut ralentir fortement les calculs et provoquer des expirations de délai. Le noyau de preuve ne change pas ; 0/7 démonstrations intégrales.
Démo Linux : 1 tâche en mode summary puis reprise de 2 tâches en mode all, budget 10 timeout 10. 2005 événements dans 5 journaux, 3 tâches terminées et 33 en attente. Le mode python n'a pas été testé en charge. Aucun test Windows effectué.
