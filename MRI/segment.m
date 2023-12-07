function [seg, seg_time] = segment(signal, time, event_location, segment_size)
%% Signal segmentation according to event location and time vector
%
% INPUTS:
%
% signal = time-series
% time = time vector
% event-location = event_marker (in seconds)
% segment_size = desired segment size (in seconds)
%
% OUTPUTS:
%
% seg = signal segment
% seg_time = time 

segment_end = event_location + segment_size;

seg = signal(time >= event_location & time < segment_end);
seg_time = time(time >= event_location & time < segment_end);

end