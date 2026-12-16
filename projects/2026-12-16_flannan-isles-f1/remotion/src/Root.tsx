import {Composition} from 'remotion';
import {Short, ShortProps, totalFrames} from './Short';
import project from '../public/project.json';

// project.json is written per project: scenes, captions, audio files (all in public/)
export const Root = () => (
  <Composition id="Short" component={Short} width={1080} height={1920} fps={30}
    durationInFrames={totalFrames(project as ShortProps)} defaultProps={project as ShortProps} />
);
