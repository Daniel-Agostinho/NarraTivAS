%% Data Import
close all; clear; clc

path = 'Autismo';
files = dir(path);
subjects = {files(3:end).name};%DS: 3 corresponde às 3 pastas mães que o código deve excluir

%for i = 1:size(subjects) %DS: size - tamanho dos sujeitos a correr no código
    importData(subjects{1});
%end

cd 'C:\NarraTivAS'% DS acrescentei

%% Load Subjects

data_folder = 'Raw'; % change here as needed {'Raw' or 'Clean'}
files = dir(fullfile(data_folder, '*.mat'));
for i = 1:size(files)
    Subject(i) = load(fullfile(data_folder, files(i).name));
end

%% Display Raw Data

for i = 1:size(Subject,2)
    dispData(Subject(i));
end

%% Preprocessing

path = 'Autismo';
files = dir(path);
subjects = {files(3:end).name}; %DS: 3 corresponde às 3 pastas mães que o código deve excluir

for i = 1:size(Subject, 1)
    preprocess(Subject(i), subjects{i});
end
