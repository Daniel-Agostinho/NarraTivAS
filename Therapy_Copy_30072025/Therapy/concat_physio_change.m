function concat_physio_change(path)
%% CONCATENATES ALL FAMILIES PHYSIOLOGICAL CHANGE DATA AND SAVES TO EXCEL TABLE
%
% INPUTS:
%
% path = path with physiological change '.mat' files

files = dir(path);
files([files.isdir]) = [];

all_fams_physio_change = struct([]);
    
for i = 1:length(files)

    load([files(i).folder, '\', files(i).name]);

    all_fams_physio_change = [all_fams_physio_change, FamilyChange];

end

if not(isfolder('Change_Results'))
    mkdir('Change_Results');
end

all_fams_physio_change = struct2table(all_fams_physio_change);
writetable(all_fams_physio_change, fullfile('Change_Results', 'EDA_Change.xls'))

end