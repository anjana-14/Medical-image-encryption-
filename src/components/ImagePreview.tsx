import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Download } from 'lucide-react';

interface ImagePreviewProps {
  src: string;
  title: string;
  file?: File | null;
  onDownload?: () => void;
}

export default function ImagePreview({ src, title, file, onDownload }: ImagePreviewProps) {
  const formatFileSize = (bytes: number) => {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(2) + ' KB';
    return (bytes / (1024 * 1024)).toFixed(2) + ' MB';
  };

  return (
    <Card className="bg-slate-900/50 border-slate-700">
      <CardHeader>
        <CardTitle className="text-white text-sm flex items-center justify-between">
          <span>{title}</span>
          {onDownload && (
            <Button
              onClick={onDownload}
              size="sm"
              variant="outline"
              className="border-slate-600 text-slate-300 hover:bg-slate-800"
            >
              <Download className="w-4 h-4 mr-1" />
              Download
            </Button>
          )}
        </CardTitle>
      </CardHeader>
      <CardContent>
        <div className="aspect-square bg-slate-800 rounded-lg overflow-hidden mb-3">
          <img
            src={src}
            alt={title}
            className="w-full h-full object-contain"
          />
        </div>
        {file && (
          <div className="text-xs text-slate-400 space-y-1">
            <p>File: {file.name}</p>
            <p>Size: {formatFileSize(file.size)}</p>
            <p>Type: {file.type}</p>
          </div>
        )}
      </CardContent>
    </Card>
  );
}