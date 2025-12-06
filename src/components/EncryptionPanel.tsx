import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { useToast } from '@/hooks/use-toast';
import { Loader2, Upload, Download, Lock } from 'lucide-react';
import ImagePreview from './ImagePreview';
import ParameterForm from './ParameterForm';

export default function EncryptionPanel() {
  const [originalImage, setOriginalImage] = useState<File | null>(null);
  const [originalPreview, setOriginalPreview] = useState<string>('');
  const [encryptedPreview, setEncryptedPreview] = useState<string>('');
  const [encryptedFilename, setEncryptedFilename] = useState<string>('');
  const [isEncrypting, setIsEncrypting] = useState(false);
  const [parameters, setParameters] = useState({
    seed: '0.5',
    r: '3.9',
    key: ''
  });
  const { toast } = useToast();

  const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      if (!file.type.startsWith('image/')) {
        toast({
          title: 'Invalid file type',
          description: 'Please upload an image file (PNG, JPG, JPEG)',
          variant: 'destructive'
        });
        return;
      }

      setOriginalImage(file);
      const reader = new FileReader();
      reader.onloadend = () => {
        setOriginalPreview(reader.result as string);
      };
      reader.readAsDataURL(file);
      setEncryptedPreview('');
      setEncryptedFilename('');
    }
  };

  const handleEncrypt = async () => {
    if (!originalImage) {
      toast({
        title: 'No image selected',
        description: 'Please upload an image first',
        variant: 'destructive'
      });
      return;
    }

    if (!parameters.key || parameters.key.length < 4) {
      toast({
        title: 'Invalid key',
        description: 'Encryption key must be at least 4 characters',
        variant: 'destructive'
      });
      return;
    }

    setIsEncrypting(true);

    try {
      const formData = new FormData();
      formData.append('image', originalImage);
      formData.append('seed', parameters.seed);
      formData.append('r', parameters.r);
      formData.append('key', parameters.key);

      const response = await fetch('http://localhost:5000/api/encrypt', {
        method: 'POST',
        body: formData
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || 'Encryption failed');
      }

      setEncryptedFilename(data.encrypted_filename);
      setEncryptedPreview(`http://localhost:5000/api/preview/encrypted/${data.encrypted_filename}`);

      toast({
        title: 'Encryption successful',
        description: 'Your image has been encrypted successfully',
      });
    } catch (error) {
      toast({
        title: 'Encryption failed',
        description: error instanceof Error ? error.message : 'An error occurred',
        variant: 'destructive'
      });
    } finally {
      setIsEncrypting(false);
    }
  };

  const handleDownload = () => {
    if (encryptedFilename) {
      window.open(`http://localhost:5000/api/download/encrypted/${encryptedFilename}`, '_blank');
    }
  };

  return (
    <div className="max-w-6xl mx-auto">
      <Card className="bg-slate-800/50 border-slate-700">
        <CardHeader>
          <CardTitle className="text-white flex items-center gap-2">
            <Lock className="w-5 h-5 text-blue-400" />
            Encrypt Medical Image
          </CardTitle>
          <CardDescription className="text-slate-400">
            Upload an image and set encryption parameters to secure your medical data
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          {/* Upload Section */}
          <div className="space-y-2">
            <Label htmlFor="upload" className="text-white">Upload Image</Label>
            <div className="border-2 border-dashed border-slate-600 rounded-lg p-8 text-center hover:border-blue-500 transition-colors cursor-pointer bg-slate-900/50">
              <input
                id="upload"
                type="file"
                accept="image/*"
                onChange={handleImageUpload}
                className="hidden"
              />
              <label htmlFor="upload" className="cursor-pointer">
                <Upload className="w-12 h-12 text-slate-400 mx-auto mb-4" />
                <p className="text-white mb-2">Click to upload or drag and drop</p>
                <p className="text-sm text-slate-400">PNG, JPG, JPEG (Max 16MB)</p>
              </label>
            </div>
          </div>

          {/* Parameters */}
          <ParameterForm parameters={parameters} setParameters={setParameters} />

          {/* Encrypt Button */}
          <Button
            onClick={handleEncrypt}
            disabled={!originalImage || isEncrypting}
            className="w-full bg-blue-500 hover:bg-blue-600 text-white"
            size="lg"
          >
            {isEncrypting ? (
              <>
                <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                Encrypting...
              </>
            ) : (
              <>
                <Lock className="mr-2 h-4 w-4" />
                Encrypt Image
              </>
            )}
          </Button>

          {/* Image Previews */}
          {(originalPreview || encryptedPreview) && (
            <div className="grid md:grid-cols-2 gap-6 mt-6">
              {originalPreview && (
                <ImagePreview
                  src={originalPreview}
                  title="Original Image"
                  file={originalImage}
                />
              )}
              {encryptedPreview && (
                <ImagePreview
                  src={encryptedPreview}
                  title="Encrypted Image"
                  onDownload={handleDownload}
                />
              )}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}