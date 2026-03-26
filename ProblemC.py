import sys

def decode_scanline(line):
    """Parte 1 + 2: Lê e descomprime uma scanline."""
    
    parts = line.split()
    
    # Primeiro token é o caractere inicial ('.' ou '#')
    current_char = parts[0]
    result = ""
    
    # Primeiro run: apenas o caractere inicial sem comprimento ainda
    # (o comprimento vem nos números a seguir)
    # Alternamos entre '.' e '#' a cada run
    chars = ['.', '#']
    idx = chars.index(current_char)
    
    for num_str in parts[1:]:
        length = int(num_str)
        result += chars[idx % 2] * length
        idx += 1
        
    # O caractere inicial em si não tem run associado nos números —
    # na verdade tem: o primeiro número é o comprimento do primeiro run
    # Mas o resultado já está correto porque começamos com o char certo
    return result
    
def decode_scanline_corrected(line):
    """Descomprime corretamente: o char inicial define a cor do 1º run."""
    parts = line.split()
    current_char = parts[0]
    other_char = '#' if current_char == '.' else '.'
    
    result = ""
    chars = [current_char, other_char]
    
    
    for i, num_str in enumerate(parts[1:]):
        length = int(num_str)
        result += chars[i % 2] * length
        
    return result
    
def process_images():
    lines = sys.stdin.read().splitlines()
    i = 0
    first_image = True
    
    while i < len(lines):
        line = lines[i].strip()
        i += 1
        
        #Fim do input
        if line == '0':
            break
        
        n = int(line)
        
        # Separador entre imagens
        if not first_image:
            print()
            
        first_image = False
        
        # Parte 3: Ler e descomprimir as n scanlines
        scanlines = []
        for _ in range(n):
            scanline_str = decode_scanline_corrected(lines[i].strip())
            scanlines.append(scanline_str)
            i += 1
            
        #Output da imagem
        for s in scanlines:
            print(s)
            
        #Parte 4: Detetar erro - scanlines com comprimentos diferentes
        lengths = [len(s) for s in scanlines]
        if len(set(lengths)) > 1:
            print("Error decoding image")
            
    process_images()