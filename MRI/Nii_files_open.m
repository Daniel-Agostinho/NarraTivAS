function nscans = Nii_files_open(subject, run)
% Code to see the scans number
    r = {'Run1', 'Run2', 'Run3'};

    name_of_run = [subject, '_', r{run}, '_AP'];

    file_loc = ['Autismo\', subject, '\Images\Nii_Files\',  name_of_run, '.nii.gz'];
    data = niftiread(file_loc);
    nscans = size(data, 4);
end
