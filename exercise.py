movies_best_actor = {
    "The King's Speech",
    "The Artist",
    "Lincoln",
    "Dallas Buyers Club",
    "The Theory of Everything",
    "The Revenant",
    "Manchester by the Sea",
    "Darkest Hour",
    "Bohemian Rhapsody",
    "Joker",
    "The Father"
}
movies_best_screenplay = {
    "The King's Speech",
    "Midnight in Paris",
    "Django Unchained",
    "Her",
    "Birdman",
    "Spotlight",
    "Manchester by the Sea",
    "Get Out",
    "Green Book",
    "Parasite",
    "Promising Young Woman"
}
print('won both', movies_best_actor&movies_best_screenplay)
print('won either', movies_best_actor|movies_best_screenplay)
print('best actor but not best screenplay', movies_best_actor-movies_best_screenplay)
print('exactly one', movies_best_actor^movies_best_screenplay)
print('actors subset movies?', (movies_best_actor.issubset(movies_best_screenplay)))
print('actors subset movies?', (movies_best_actor.issuperset(movies_best_screenplay)))
print('actors subset movies?', (movies_best_actor.isdisjoint(movies_best_screenplay)))