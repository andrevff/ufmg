def estacionamento(h_in, m_in, h_out, m_out):
    entrada_min = h_in * 60 + m_in
    saida_min = h_out * 60 + m_out

    tempo_total_min = saida_min - entrada_min

    if tempo_total_min == 0:
        return 0.0

    horas_cobradas = tempo_total_min // 60
    if tempo_total_min % 60 != 0:
        horas_cobradas += 1

    return float(horas_cobradas)