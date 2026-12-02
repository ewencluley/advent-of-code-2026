from pickletools import optimize

route = ['r', 'o', 'y', 'g', 'b', 'v']
reversed_route = list(reversed(route))
optimized_instruction_order = dict((w, idx) for idx, w in enumerate(['r', *reversed_route[:-1]]))

def execute(instructions):
  counter = 0
  for instruction in instructions:
    print("moving to waypoint:", instruction)
    while True:
      counter +=1
      waypoint = route[counter % len(route)]
      print(waypoint)
      if waypoint == instruction:
        break
    print("reached desired waypoint, counter:", counter)
  return counter

def priority(element):
  return optimized_instruction_order[element]

def rearrange(instructions):
  return sorted(instructions, key=priority)

if __name__ == '__main__':
  with open('day2_input.txt') as program:
    inst = list(program.readline().strip())
    sorted_inst = rearrange(inst)
    count = execute(sorted_inst)
    print(count)