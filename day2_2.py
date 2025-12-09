id_ranges="959517-995437,389276443-389465477,683-1336,15687-26722,91613-136893,4-18,6736-12582,92850684-93066214,65-101,6868676926-6868700146,535033-570760,826141-957696,365650-534331,1502-2812,309789-352254,79110404-79172400,18286593-18485520,34376-65398,26-63,3333208697-3333457635,202007-307147,1859689-1936942,9959142-10053234,2318919-2420944,5142771457-5142940464,1036065-1206184,46314118-46413048,3367-6093,237-481,591751-793578"

def is_sequence(number):
    number=str(number)
    number_len=len(number)
    if number_len<2:
        return False
    for sub_len in range(1,number_len//2+1):
        if number_len % sub_len != 0:
            continue
        substring=number[:sub_len]
        repeats=number_len//sub_len
        if substring*repeats==number:
            return True
    return False

total_invalid_ids=0
for id_range in id_ranges.strip().split(','):
    start_id=int(id_range[0])
    end_id=int(id_range[1])
    for i in range(start_id,end_id+1):
        if is_sequence(i):
            total_invalid_ids+=i 

print(total_invalid_ids)


