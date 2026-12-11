x = open(r"C:\Users\rukud\OneDrive\Documents\Fun Stuff\Layers.txt", 'r+')
y = open(r"C:\Users\rukud\OneDrive\Documents\Fun Stuff\Erosion_history.txt", 'r+')
# x.seek(0)
# print(x.read())
# x.seek(0)
# line = x.read()
# print(line)
# x.seek(0)
# line = x.readline()
# print(line.strip())
x.seek(0)
layers = []
for line in x:
     layers.append(line.strip())

name = []
depth = []
environment = []

for i in range(0, len(layers), 1):
     store = layers[i].split(',')
     name.append(store[0])
     depth.append(store[1])
     environment.append(store[2])

erosion_history = []
thickness = [5, 3, 1, 3]
def erosion_event (total_erosion):
      total_erosion = int(input('Input the total amount of erosion experienced: ',))
     #  if total_erosion < thickness:
     #      thickness[-1] = thickness[-1] - total_erosion
     #  else:
     #      del thickness[-1]
      
      depth = [i - total_erosion for i in depth] 
      for i in range(0, len(depth), 1):
            if depth[i] <= 0:
                  del depth[i]
                  del name[i]
                  del environment[i]
                  del thickness[i]
# deal with situation where thickness is removed and carries down to another remaining layer

if input('Would you like to add a new layer: Y/N\n',).capitalize() == 'Y':
     new_name = (input('Layer name: ',)).capitalize()
     new_depth = (input('Layer depth: ',))
     new_environment = (input('Layer environment: ',)).capitalize()

     if '' in new_name: 
          new_name.replace('', '_')

     if '' in new_environment:
               new_environment.replace('', '_')

     name.append(new_name)
     depth.append(new_depth)
     environment.append(new_environment)   
     
for inner in range(0, (len(depth)), 1):
          for outer in range(1, len(depth), 1):
               if depth[inner] > depth[outer]:
                    temp = depth[inner]
                    depth[inner] = depth[outer]
                    depth[outer] = temp

                    temp = name[inner]
                    name[inner] = name[outer]
                    name[outer] = temp

                    temp = environment[inner]
                    environment[inner] = environment[outer]
                    environment[outer] = temp

new_layer = name[-1] + ',' + depth[-1] + ',' + environment[-1]
x.truncate(0)
x.seek(0)
for i in range(0, len(name), 1):
     line = name[i] + ',' + str(depth[i]) + ',' + environment[i]
     if i >= 1: 
          x.write(f'\n{line}')
     else:
          x.write(f'{line}')

x.close()    
#x.write(f'\n{new_layer}')

# print(layers, '\n')
# layer1 = layers[0].split(',')
# layer2 = layers[1].split(',')
# layer3 = layers[2].split(',')

# number = layer1[1]
# number = int(number)
# print(type(number), number)
# print(layer1, '\n', layer2, '\n', layer3)
#x.append('whatever user wants to append')
     