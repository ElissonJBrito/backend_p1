from category import Category

def print_events(events):
    for e in events:
        print(type(e).__name__, vars(e))

def run_demo():
    # 1) Criação
    cat = Category(name="Filmes", description="Categoria de filmes")
    print("Criada:", cat.to_dict())
    print("\nEventos após criação:")
    print_events(cat.events)

    # 2) Serialização e reconstrução
    serialized = cat.to_dict()
    cat2 = Category.from_dict(serialized)
    print("\nReconstruída:", cat2.to_dict())
    print("Eventos da reconstruída:", len(cat2.events), "(observação: reconstrução também dispara CategoryCreated)")

    # 3) Atualização
    cat.update(name="Séries e Filmes", description="Nova descrição")
    print("\nApós update:", cat.to_dict())
    print("Eventos atuais:")
    print_events(cat.events)

    # 4) Desativar/Ativar
    cat.deactivate()
    cat.activate()
    print("\nApós desativar/ativar:", cat.to_dict())
    print("Eventos finais:")
    print_events(cat.events)

if __name__ == "__main__":
    run_demo()
