def process_file(filename):
    try:
        f = open(filename, 'r')
        f.close()
        print("OK")
    except IOError:
        print("Caught the I/O error")
    finally:
        print("Done")

print("--- Start program ---")
process_file("input.txt")
process_file("123456.py")