def analyze_sequence(sample_id, sequence):

    a_count = sequence.count("A")
    t_count = sequence.count("T")
    c_count = sequence.count("C")
    g_count = sequence.count("G")

    length = len(sequence)

    gc_content = ((g_count + c_count) / length) * 100

    print(f"\n--- {sample_id} ---")
    print("Length:", length)

    print("A:", a_count)
    print("T:", t_count)
    print("C:", c_count)
    print("G:", g_count)

    print("GC Content:", round(gc_content, 2), "%")

    if gc_content > 50:
        print("Classification: High GC DNA")
    else:
        print("Classification: Low GC DNA")