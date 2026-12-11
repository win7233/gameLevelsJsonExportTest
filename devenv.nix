{ pkgs, lib, config, inputs, ... }:{
packages = with pkgs; [
	python314
	python314Packages.pygame-ce
];

enterShell = ''
	echo "Hello, pygame"
	'';
}
