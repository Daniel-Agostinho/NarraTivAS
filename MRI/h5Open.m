%Open and read .h5 files

%display in the command window the information
h5disp('test1.h5')

%info in strcture
%data=h5info('test1.h5')

%save data as matlab file .mat
%save('data')
 
h5read("test1.h5", '/98:D3:B1:FD:3D:FB/raw/channel_3')
 
